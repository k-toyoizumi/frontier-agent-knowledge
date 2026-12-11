---
type: Security Note
title: "OpenSandbox: AAIF加入のサンドボックス基盤"
description: "OpenSandboxは外向き通信の資格情報を管理するvaultを文書化している。"
tags: [security, sandbox, aaif, alibaba]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/guides/credential-vault.md"
  - resource: "https://aaif.io/news/agentic-ai-foundation-announces-four-new-projects"
x-pola-company: qwen
x-pola-category: agent-security
x-pola-published: 2026-10-22
x-pola-verification: primary-scoped
---

# 要点

OpenSandboxは外向き通信の資格情報を管理するvaultを文書化している。

AAIF加入の根拠は発表、機能の根拠は実装ガイド。利用時は通信先と秘密値が実行環境に露出しないことを別々に試験する。

## 根拠と関連文書

[資料1](https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/guides/credential-vault.md) ・ [資料2](https://aaif.io/news/agentic-ai-foundation-announces-four-new-projects) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/agent-security/20261022_opensandbox-aaif.md)

- [エージェントセキュリティまとめ](summary.md)
- [AAIF新規プロジェクト](../agent-standardization/20261022_aaif-open-responses-openenv-opensandbox.md)
- [学習環境の封じ込め](20261023_openai-training-environment-containment.md)
