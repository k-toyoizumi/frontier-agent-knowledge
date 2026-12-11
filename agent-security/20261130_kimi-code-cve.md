---
type: Security Note
title: "Kimi Codeの認可問題 CVE-2026-139889"
description: "CVE-2026-139889はKimi Codeのツール認可に関する報告。"
tags: [security, cve, moonshot, kimi-code]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://osv.dev/vulnerability/CVE-2026-139889"
x-pola-company: moonshot
x-pola-category: agent-security
x-pola-published: 2026-11-30
x-pola-verification: primary-scoped
---

# 要点

CVE-2026-139889はKimi Codeのツール認可に関する報告。

OSV掲載は11月30日UTC。記述は2.5.2まで、ローカルアクセスが前提。下限や修正版はこの記録から推定せず、Tower機能追加を修正証拠にしない。

## 根拠と関連文書

[資料1](https://osv.dev/vulnerability/CVE-2026-139889) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/agent-security/20261130_kimi-code-cve.md)

- [エージェントセキュリティまとめ](summary.md)
- [Kimi Code Towerモード](../agent-engineering/20261210_kimi-code-tower-mode.md)
