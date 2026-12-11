---
type: Security Note
title: "Kimi Codeの認可問題CVE報告"
description: "MoonshotのコーディングエージェントKimi Code 2.5系の認可問題がCVEとして第三者報告され、エージェント製品も通常の脆弱性管理の対象であることが示された。"
tags: [security, cve, moonshot, kimi-code]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: kimi-code-cve
    resource: https://go2-ai.com/en/entities/kimi-code/
    title: "Kimi Code entity summary (secondary)"
    author: Secondary aggregation
    last_modified: 2026-11-30
x-pola-company: moonshot
x-pola-category: agent-security
x-pola-published: 2026-11-30
x-pola-verification: secondary-only
---

# Overview
2026年11月30日に、Kimi Code 2.5.0〜2.5.2の認可問題がCVEとして第三者報告された。コーディングエージェント製品自体の脆弱性管理が論点になる。

# Key findings
- 対象はKimi Code 2.5系の認可問題である。詳細なCVE番号と修正版は原典確認が残る。
- Kimi Codeは12月10日の2.10.0でTowerモードを単一のJavaScriptサンドボックスへ統合するなど、権限境界の再設計も進めている。

# Verification status
二次集約経由の確認であり、CVE原典の確定が残るため `draft` とする。

# Implications for agent development
- エージェント製品は通常のソフトウェア脆弱性管理（CVE追跡、更新、権限レビュー）の対象として扱う。
- オーケストレーションをサンドボックス内コードとして実行する設計は、権限境界の置き方として参考になる。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [Kimi Code Towerモード](../agent-engineering/20261210_kimi-code-tower-mode.md)

# Citations
- Third-party CVE report on Kimi Code 2.5.0-2.5.2 authorization issue, 2026-11-30 (secondary aggregation checked 2026-12-12).
