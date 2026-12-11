#!/usr/bin/env python3
"""Print an OKF document template. Usage: new_doc.py <category> <yyyymmdd> <slug> <title>"""
import sys
cat, date, slug, title = sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4]
print(f"""---
type: Technical Report Note
title: "{title}"
description: "一文の要約をここに書く。"
tags: [{cat}]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: {{ by: muse/pola, at: 2026-12-12T00:00:00+09:00 }}
verified: []
sources:
  - id: source-id
    resource: https://example.com/primary-source
    title: "原典タイトル"
    author: Publisher
    last_modified: {date[:4]}-{date[4:6]}-{date[6:8]}
x-pola-category: {cat}
x-pola-published: {date[:4]}-{date[4:6]}-{date[6:8]}
---

# Overview

# Key findings

# Implications for agent development

# Relations
- [{cat}まとめ](summary.md)

# Citations
""")
print(f"# save as: {cat}/{date}_{slug}.md", file=sys.stderr)
