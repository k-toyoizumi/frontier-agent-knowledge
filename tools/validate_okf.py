#!/usr/bin/env python3
"""Validate OKF structure of frontier-agent-knowledge.

Errors (exit 1): missing type, dated doc without status, missing category
summary/index, broken relative links, summary coverage gaps,
superseded_by target missing.
Warnings (exit 0): draft documents, stale_after passed, draft without a
verification note, dated docs missing sources.
"""
import os, re, sys
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CATS = ["alignment","agent-standardization","agent-engineering","agent-security","safety-evaluation","external-evaluation","models-and-training","embodied-agents","dev-environment","essays-and-philosophy"]
RESERVED = {"index.md", "log.md"}

def frontmatter(text):
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---", 4)
    if end < 0:
        return None
    return text[4:end]

def main():
    errors, warnings = [], []
    now = datetime.now(timezone.utc)
    md_files = []
    for dp, _, fs in os.walk(ROOT):
        if ".git" in dp:
            continue
        for f in fs:
            if f.endswith(".md"):
                md_files.append(os.path.join(dp, f))
    for p in md_files:
        rel = os.path.relpath(p, ROOT)
        text = open(p, encoding="utf-8").read()
        base = os.path.basename(p)
        if base not in RESERVED and rel not in ("README.md", "AGENTS.md"):
            fm = frontmatter(text)
            if fm is None or not re.search(r"^type:\s*\S+", fm, re.M):
                errors.append(f"{rel}: missing frontmatter type")
                fm = fm or ""
            m = re.search(r"^status:\s*(\S+)", fm, re.M)
            status = m.group(1) if m else ""
            if status == "draft":
                warnings.append(f"{rel}: draft (primary source unverified)")
                if "Verification status" not in text and "検証" not in text:
                    warnings.append(f"{rel}: draft without verification note")
            m = re.search(r"^stale_after:\s*(\S+)", fm, re.M)
            if m:
                try:
                    dt = datetime.fromisoformat(m.group(1))
                    if dt < now:
                        warnings.append(f"{rel}: stale_after passed ({m.group(1)})")
                except ValueError:
                    errors.append(f"{rel}: unparseable stale_after")
            m = re.search(r"^superseded_by:\s*(\S+)", fm, re.M)
            if m:
                target = os.path.normpath(os.path.join(os.path.dirname(p), m.group(1)))
                if not os.path.exists(target):
                    errors.append(f"{rel}: superseded_by target missing")
            if re.match(r"^\d{8}_", base) and "sources:" not in fm:
                warnings.append(f"{rel}: dated doc without sources")
            if re.match(r"^\d{8}_", base) and not status:
                errors.append(f"{rel}: dated doc without status")
        for m in re.finditer(r"\]\(([^)]+)\)", text):
            u = m.group(1)
            if u.startswith(("http://", "https://", "#")):
                continue
            target = os.path.normpath(os.path.join(os.path.dirname(p), u))
            if not os.path.exists(target):
                errors.append(f"{rel}: broken link {u}")
    for c in CATS:
        d = os.path.join(ROOT, c)
        for need in ("summary.md", "index.md"):
            if not os.path.exists(os.path.join(d, need)):
                errors.append(f"{c}: missing {need}")
        summ_path = os.path.join(d, "summary.md")
        if os.path.exists(summ_path):
            summ = open(summ_path, encoding="utf-8").read()
            for f in sorted(os.listdir(d)):
                if re.match(r"^\d{8}_.*\.md$", f) and f not in summ:
                    errors.append(f"{c}/{f}: not linked from summary.md")
    for w in warnings:
        print("WARN", w)
    if errors:
        for e in errors:
            print("ERROR", e)
        print(f"OKF validation FAILED: {len(errors)} errors, {len(warnings)} warnings")
        return 1
    print(f"OKF validation passed ({len(warnings)} warnings)")
    return 0

if __name__ == "__main__":
    sys.exit(main())
