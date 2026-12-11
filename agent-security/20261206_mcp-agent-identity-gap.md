---
type: Security Note
title: "MCPのエージェント同一性ギャップ"
description: "MCP認可拡張には非対話の機械間認証と企業管理の認可がある。"
tags: [security, mcp, identity, auth]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://modelcontextprotocol.io/extensions/auth/overview"
x-pola-category: agent-security
x-pola-published: 2026-12-06
x-pola-verification: primary-scoped
---

# 要点

MCP認可拡張には非対話の機械間認証と企業管理の認可がある。

従業員専用という要約は狭すぎる。クライアント認証だけでは委任元・実行主体・タスク単位の制限を証明できない。

## 根拠と関連文書

[資料1](https://modelcontextprotocol.io/extensions/auth/overview) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/agent-security/20261206_mcp-agent-identity-gap.md)

- [エージェントセキュリティまとめ](summary.md)
- [MCP仕様 2026-07-28](../agent-standardization/20260728_mcp-specification-stateless.md)
- [Patchwork AGI](../safety-evaluation/20261130_patchwork-agi.md)
