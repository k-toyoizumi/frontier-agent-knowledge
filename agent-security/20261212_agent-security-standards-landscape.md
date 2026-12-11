---
type: Security Note
title: "OWASP ASI06とメモリ汚染"
description: "OWASP ASI06はメモリと文脈の汚染を独立したリスクとして扱う。"
tags: [security, owasp, mitre, nist, prompt-injection]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/"
x-pola-category: agent-security
x-pola-published: 2026-12-12
x-pola-verification: partial
---

# 要点

OWASP ASI06はメモリと文脈の汚染を独立したリスクとして扱う。

MITRE・NISTを含む合意の範囲は未照合。長期保存前に情報源・対象案件・利用期限を点検するのは本庫の提案。

## 根拠と関連文書

[資料1](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/agent-security/20261212_agent-security-standards-landscape.md)

- [エージェントセキュリティまとめ](summary.md)
- [IETF MCPセキュリティ考慮事項](20261201_ietf-mcp-security-considerations.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)
