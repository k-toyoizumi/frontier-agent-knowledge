#!/usr/bin/env python3
"""Check OKF v0.3 frontmatter and this repository's editorial conventions.

Requires PyYAML (tools/requirements.txt). The check does not verify source claims
or implement an OKF consumer. Use --base REF to check generation timestamps.
"""
import argparse
import datetime as dt
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

try:
    import yaml
except ImportError:
    sys.exit("Install the validator dependencies from tools/requirements.txt")

ROOT = Path(__file__).resolve().parents[1]
RESERVED = {"index.md", "log.md"}
CATEGORIES = set("""
alignment agent-standardization agent-engineering agent-security safety-evaluation
external-evaluation models-and-training embodied-agents dev-environment
""".split())
DATED = re.compile(r"^(\d{8})_[a-z0-9][a-z0-9-]*\.md$")
ISO = re.compile(r"^\d{4}-\d{2}-\d{2}(?:[Tt]\d{2}:\d{2}:\d{2}(?:\.\d+)?(?:[Zz]|[+-]\d{2}:\d{2}))?$")
ACTOR = re.compile(r"^(?:\S+/\S+|[a-zA-Z][a-zA-Z0-9+.-]*:\S.*)$")
INLINE = re.compile(r"\[[^\]\n]+\]\(([^()\s]+)\)")


class FrontmatterLoader(yaml.SafeLoader):
    """Reject duplicate mapping keys and use YAML 1.2 booleans."""
    yaml_implicit_resolvers = {
        k: [(tag, exp) for tag, exp in v if tag != "tag:yaml.org,2002:bool"]
        for k, v in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }


FrontmatterLoader.add_implicit_resolver(
    "tag:yaml.org,2002:bool", re.compile(r"^(?:true|True|TRUE|false|False|FALSE)$"),
    list("tTfF"),
)


def unique_mapping(loader, node):
    result = {}
    for key, value in node.value:
        name = loader.construct_object(key)
        if not isinstance(name, str):
            raise ValueError("frontmatter mapping keys must be strings")
        if name in result:
            raise ValueError(f"duplicate frontmatter key {name!r}")
        result[name] = loader.construct_object(value)
    return result


FrontmatterLoader.add_constructor("tag:yaml.org,2002:map", unique_mapping)


def parse_frontmatter(text):
    lines = text.splitlines()
    if not lines or lines[0] != "---":
        return {}, text
    try:
        close = lines.index("---", 1)
    except ValueError as exc:
        raise ValueError("unclosed frontmatter") from exc
    data = yaml.load("\n".join(lines[1:close]), Loader=FrontmatterLoader)
    if not isinstance(data, dict):
        raise ValueError("frontmatter must be a mapping")
    return data, "\n".join(lines[close + 1 :])


def timestamp(value):
    if isinstance(value, dt.datetime) and value.tzinfo:
        return value.astimezone(dt.timezone.utc)
    if isinstance(value, dt.date) and not isinstance(value, dt.datetime):
        return dt.datetime.combine(value, dt.time(), dt.timezone.utc)
    if isinstance(value, str) and ISO.fullmatch(value):
        parsed = dt.datetime.fromisoformat(value.upper().replace("Z", "+00:00"))
        return parsed.replace(tzinfo=dt.timezone.utc) if parsed.tzinfo is None else parsed.astimezone(dt.timezone.utc)
    raise ValueError("expected an RFC 3339 date or date-time with offset")


def events(fm):
    value = fm.get("verified", [])
    return [value] if isinstance(value, dict) else value


def resolve(root, path, uri):
    part = urlsplit(uri)
    if part.scheme or part.netloc:
        return None
    target = unquote(part.path)
    if not target:
        return path
    ret = ((root / target.lstrip("/")) if target.startswith("/") else path.parent / target).resolve()
    if not ret.is_relative_to(root):
        raise ValueError("path leaves the knowledge bundle")
    return ret


def normalized(body):
    # Ignore whitespace and destination-only edits when checking the reset.
    return " ".join(INLINE.sub(lambda m: m.group(0).split("](")[0] + "]()", body).split())


def validate(root, base=None):
    root = root.resolve()
    errors, warnings, docs = [], [], {}
    for p in sorted(root.rglob("*.md")):
        if any(part.startswith(".") for part in p.relative_to(root).parts):
            continue
        if not p.resolve().is_relative_to(root):
            errors.append(f"{p.relative_to(root)}: file resolves outside bundle")
            continue
        try:
            docs[p] = parse_frontmatter(p.read_text(encoding="utf-8"))
        except (ValueError, yaml.YAMLError) as exc:
            errors.append(f"{p.relative_to(root)}: {exc}")

    def concept(candidate):
        t = docs.get(candidate, ({}, ""))[0].get("type")
        return candidate is not None and candidate.name not in RESERVED and isinstance(t, str) and bool(t.strip())

    for p, (fm, body) in docs.items():
        rel = p.relative_to(root)

        def err(msg):
            errors.append(f"{rel}: {msg}")

        def warn(msg):
            warnings.append(f"{rel}: {msg}")

        if p.name in RESERVED:
            if "type" in fm:
                warn("type is ignored in a reserved file")
            continue
        if not concept(p):
            if "type" in fm or (len(rel.parts) > 1 and rel.parts[0] in CATEGORIES and (p.name == "summary.md" or DATED.fullmatch(p.name))):
                err("concept requires non-empty string type")
            continue

        m = DATED.fullmatch(p.name)
        if p.name != "summary.md":
            try:
                if not m:
                    raise ValueError
                dt.datetime.strptime(m.group(1), "%Y%m%d")
            except ValueError:
                err("repository concept name must have a valid yyyymmdd_<slug>.md date")
        for k in ("title", "description"):
            if not isinstance(fm.get(k), str) or not fm[k].strip():
                err(f"repository field {k} must be a non-empty string")
        status = fm.get("status", "stable")
        if status not in ("draft", "stable", "deprecated"):
            err("repository status must be draft, stable or deprecated")

        def check_time(value, label):
            try:
                return timestamp(value)
            except (ValueError, OverflowError) as exc:
                err(f"{label}: {exc}")
                return None

        if fm.get("stale_after") not in (None, ""):
            check_time(fm["stale_after"], "stale_after")
        gen = fm.get("generated")
        if not isinstance(gen, dict):
            err("repository field generated must be a mapping")
            gen = {}
        if not isinstance(gen.get("by"), str) or not ACTOR.fullmatch(gen["by"]):
            err("generated.by must identify an actor")
        created = check_time(gen.get("at"), "generated.at")
        checks = events(fm)
        if not isinstance(checks, list):
            err("verified must be a list or a single mapping")
            checks = []
        for check in checks:
            if not isinstance(check, dict) or not isinstance(check.get("by"), str) or not ACTOR.fullmatch(check["by"]):
                err("verified event must identify an actor")
                continue
            when = check_time(check.get("at"), "verified.at")
            if when and created and when < created:
                warn("verified event precedes generated.at; historical only")

        sources = fm.get("sources", [])
        if not isinstance(sources, list):
            err("sources must be a list")
            sources = []
        if not sources:
            warn("no sources recorded")
        ids = set()
        for source in sources:
            if not isinstance(source, dict) or not isinstance(source.get("resource"), str) or not source["resource"].strip():
                err("each source requires a non-empty resource")
                continue
            if "last_modified" in source:
                check_time(source["last_modified"], "sources.last_modified")
            if "id" in source:
                key = source["id"]
                if not isinstance(key, str) or not key or key in ids:
                    err("source id must be a unique non-empty string")
                else:
                    ids.add(key)
            author = source.get("author")
            if author is not None and (not isinstance(author, str) or not ACTOR.fullmatch(author)):
                warn("sources.author is a legacy label; confirm attribution before normalizing")

        if "superseded_by" in fm:
            try:
                if status != "deprecated" or not isinstance(fm["superseded_by"], str):
                    raise ValueError("superseded_by requires deprecated status and a concept path")
                dest = resolve(root, p, fm["superseded_by"])
                if dest == p or not concept(dest):
                    raise ValueError("superseded_by must target another concept in this repository")
                seen = {p}
                while dest and docs[dest][0].get("superseded_by"):
                    if dest in seen:
                        raise ValueError("superseded_by cycle")
                    seen.add(dest)
                    next_uri = docs[dest][0]["superseded_by"]
                    dest = resolve(root, dest, next_uri) if isinstance(next_uri, str) else None
                    if dest is not None and dest not in docs:
                        break
            except ValueError as exc:
                err(str(exc))

        if base and created:
            prior = subprocess.run(["git", "show", f"{base}:{rel.as_posix()}"], cwd=root, capture_output=True, text=True)
            if prior.returncode == 0:
                old, old_body = parse_frontmatter(prior.stdout)
                og = old.get("generated")
                if isinstance(og, dict) and (normalized(old_body) != normalized(body) or old.get("description") != fm.get("description")):
                    when = check_time(og.get("at"), "base generated.at")
                    if when and created <= when:
                        err("content changed: advance generated.at to reset current verification")
                    if any(check not in checks for check in events(old)):
                        err("keep prior verification events as history")

    index = docs.get(root / "index.md")
    if not index or index[0].get("okf_version") != "0.3":
        errors.append("index.md: repository requires okf_version: \"0.3\"")
    for cat in sorted(CATEGORIES):
        for name in ("index.md", "summary.md"):
            if root / cat / name not in docs:
                errors.append(f"{cat}/{name}: missing")
    for p, (_, body) in docs.items():
        if p == root / "index.md" or p.parent.name in CATEGORIES and p.name in {"index.md", "summary.md"} or p == root / "reviews/index.md":
            for uri in INLINE.findall(body):
                try:
                    dest = resolve(root, p, uri)
                    if dest is not None and not dest.exists():
                        errors.append(f"{p.relative_to(root)}: missing navigation target {uri}")
                except ValueError as exc:
                    errors.append(f"{p.relative_to(root)}: {uri}: {exc}")
    return errors, warnings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", help="Git ref for meaningful-change timestamp checks")
    args = parser.parse_args()
    if args.base:
        check = subprocess.run(["git", "rev-parse", "--verify", f"{args.base}^{{commit}}"], cwd=ROOT, capture_output=True, text=True)
        if check.returncode:
            parser.error("base must resolve to a commit")
        args.base = check.stdout.strip()
    errors, warnings = validate(ROOT, args.base)
    for warning in warnings:
        print(f"warning: {warning}", file=sys.stderr)
    for error in errors:
        print(f"error: {error}", file=sys.stderr)
    if errors:
        return 1
    print(f"Local OKF checks passed ({len(warnings)} warnings)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
