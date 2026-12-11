#!/usr/bin/env python3
"""Validate OKF bundle: frontmatter type, filename pattern, index links."""
import os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RESERVED = {"index.md", "log.md", "README.md", "AGENTS.md"}
DATED = re.compile(r"^\d{8}_[a-z0-9][a-z0-9-]*\.md$")
errors = []
for dirpath, _, files in os.walk(ROOT):
    if ".git" in dirpath: continue
    for f in files:
        if not f.endswith(".md"): continue
        p = os.path.join(dirpath, f)
        rel = os.path.relpath(p, ROOT)
        text = open(p, encoding="utf-8").read()
        if f in RESERVED: continue
        if f != "summary.md" and not DATED.match(f):
            errors.append(f"{rel}: filename must be yyyymmdd_<slug>.md")
        if not text.startswith("---"):
            errors.append(f"{rel}: missing frontmatter"); continue
        fm = text.split("---", 2)[1]
        if not re.search(r"^type:\s*\S", fm, re.M):
            errors.append(f"{rel}: frontmatter type is required")
        for key in ("title:", "description:", "status:", "generated:"):
            if key not in fm: errors.append(f"{rel}: missing {key}")
        if "verified: []" not in fm and "verified:" not in fm:
            errors.append(f"{rel}: missing verified")
for cat in ["alignment","agent-standardization","agent-engineering","agent-security","safety-evaluation","external-evaluation","models-and-training","embodied-agents","dev-environment"]:
    for req in ("index.md", "summary.md"):
        if not os.path.exists(os.path.join(ROOT, cat, req)):
            errors.append(f"{cat}/{req}: missing")
if errors:
    print("\n".join(errors)); sys.exit(1)
print("OKF validation passed")
