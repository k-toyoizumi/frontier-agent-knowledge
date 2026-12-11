---
type: Standard Note
title: "MCP仕様 2026-07-28: ステートレス化"
description: "MCPの現行仕様はステートレスなコアへ移行し、server/discoverを必須化し、Tasksを拡張へ移した。"
tags: [mcp, standard, aaif]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: mcp-spec-20260728
    resource: https://modelcontextprotocol.io/specification/2026-07-28
    title: "MCP specification 2026-07-28"
    author: Model Context Protocol project
    last_modified: 2026-07-28
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-07-28
---

# Overview
Model Context Protocol（MCP）は、AIアプリケーションが外部のツール、データ、プロンプトテンプレートを単一のプロトコルで発見・利用するためのオープン標準である。2026年12月時点の現行仕様は2026-07-28版である。

# Key findings
- initializeハンドシェイクを廃止し、各リクエストがプロトコル版とクライアント能力を `_meta` で運ぶステートレスなコアになった。
- Streamable HTTPの `Mcp-Session-Id` は廃止され、状態が必要なサーバーは明示的なハンドルをツール引数として返す。
- 全サーバーが対応版・能力・同一性を広告する `server/discover` が必須になった。
- ユーザー入力が必要な場合は `InputRequiredResult` を返し、クライアントが回答付きで再試行するMulti Round-Trip Requestsが導入された。
- 長時間処理は公式のTasks拡張へ移り、roots、sampling、logging、旧HTTP+SSE、OAuth Dynamic Client Registrationは非推奨となった。
- 仕様は、MCP自体はセキュリティ原則を強制できず、同意・アクセス制御・ツール安全性はホストとサーバーの責任であると明記する。
- MCPは2025年12月9日にLinux Foundation傘下のAgentic AI Foundation（AAIF）の創設プロジェクトとなった。

# Implications for agent development
- MCPサーバーを評価するときは、仕様対応だけでなく、認可、同意、監査ログ、ツールごとの権限範囲をホスト側で確認する。
- セッション前提の実装は2026-07-28版で壊れる。状態は明示ハンドルとして設計する。
- ホストがどの仕様版と拡張を実装しているかは製品ごとに異なるため、対応表を実機で確認する。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [A2Aの現状](20261208_a2a-status.md)

# Citations
- Model Context Protocol specification revision 2026-07-28.
