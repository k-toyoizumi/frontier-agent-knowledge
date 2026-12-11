---
type: Security Note
title: "IETF: MCPセキュリティ考慮事項ドラフト"
description: "MCPサーバーはツールパラメータを信頼できない入力として扱わなければならず、プロトコル合成による横移動（Protocol Pivoting）が命名された。"
resource: https://datatracker.ietf.org/doc/html/draft-mohiuddin-mcp-security-considerations-01
tags: [security, mcp, ietf, ssrf]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: ietf-mcp-security
    resource: https://datatracker.ietf.org/doc/html/draft-mohiuddin-mcp-security-considerations-01
    title: "MCP Security Considerations"
    author: IETF
    last_modified: 2026-12-01
x-pola-category: agent-security
x-pola-published: 2026-12-01
---

# Overview
IETFのInternet-Draft「MCP Security Considerations」（draft-mohiuddin-mcp-security-considerations-01、2026年12月、2027年6月7日失効）は、MCP配備のセキュリティ考慮事項を整理する。

# Key findings
- ツール呼び出しパラメータはLLM推論由来でありプロンプト注入の影響を受けるため、MCPサーバーは全パラメータを信頼できない入力として扱わなければならない。
- URLパラメータを解決先IP検証なしにHTTPクライアントへ渡す実装のSSRF類など、公開報告された脆弱性クラスが整理された。
- MCPと他エージェントプロトコルを合成した系での横移動が「Protocol Pivoting」と命名され、自動検出ツールmcp-safeguardが提示された。

# Implications for agent development
- サーバー側の入力検証は仕様準拠とは別に必須である。特にURL取得系ツールはSSRF対策（解決先IP検証、egress制限）を持つ。
- プロトコル合成（MCP＋A2A等）では、境界をまたぐ権限伝播を設計する必要がある。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [MCP仕様 2026-07-28](../agent-standardization/20260728_mcp-specification-stateless.md)
- [MCPのエージェント同一性ギャップ](20261206_mcp-agent-identity-gap.md)

# Citations
- IETF Internet-Draft draft-mohiuddin-mcp-security-considerations-01, 2026-12.
