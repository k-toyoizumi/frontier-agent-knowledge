---
type: Security Note
title: "MCPのエージェント同一性ギャップ"
description: "MCPの安定した認証拡張は従業員の同一性を扱うもので、エージェント自身の同一性は実験的仕様の段階にあり、下位層で賄う必要がある。"
tags: [security, mcp, identity, auth]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: mcp-identity-gap
    resource: https://webofmike.com/mcp-agent-identity-gap/
    title: "MCP agent identity gap (secondary)"
    author: Secondary analysis
    last_modified: 2026-12-06
x-pola-category: agent-security
x-pola-published: 2026-12-06
x-pola-verification: secondary-only
---

# Overview
2026年12月6日時点のMCP認証拡張の状況では、安定版はEnterprise-Managed Authorization（従業員をIdPで認証しID-JAGを交換）とOAuth Client Credentialsの2つである。どちらも「エージェント自身」の同一性ではない。

# Key findings
- DPoP（SEP-1932）とWorkload Identity Federation（SEP-1933）は実験的仕様で、予告なく変更・撤回されうる。
- 無人エージェントの同一性は当面、SPIFFE SVIDやゲートウェイ発行の短期トークンなど下位層で賄う必要がある。

# Verification status
拡張仕様の状況は二次要約経由で確認した。SEP原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- エージェントの資格情報は短期化し、発行主体と失効経路を明確にする。
- 従業員の委任とエージェント自身の同一性を分けて設計し、監査ログで区別できるようにする。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [MCP仕様 2026-07-28](../agent-standardization/20260728_mcp-specification-stateless.md)
- [Patchwork AGI](../safety-evaluation/20261130_patchwork-agi.md)

# Citations
- MCP auth extensions SEP-1932 / SEP-1933 status, checked 2026-12-06 (secondary summary).
