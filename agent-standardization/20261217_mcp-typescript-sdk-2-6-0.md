---
type: Standard Implementation
title: "MCP TypeScript SDK 2.6.0: 実験的EventsとTasks、Skills登録の変更"
description: "仕様改訂ではなく実装進展。Events（SEP-3415）とTasksはexperimentalでminor releaseでも変わりうる。参照サーバーv2.9.0のGHSA 2件も併記。"
tags: [mcp, sdk, events, tasks, skills]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/server%402.6.0
    title: "@modelcontextprotocol/server 2.6.0 release notes"
    last_modified: 2026-12-17
  - id: advisory
    resource: https://github.com/modelcontextprotocol/servers/security/advisories/GHSA-3vc8-qc33-7g2j
    title: "GHSA-3vc8-qc33-7g2j"
    last_modified: 2026-12-18
x-pola-company: standard
x-pola-category: agent-standardization
x-pola-published: 2026-12-17
---

# Overview
MCP TypeScript SDK 2.6.0が2026年12月17日にリリースされた。仕様自体の改訂ではなく実装進展であり、現行仕様は2026-07-28のままである。実験的Events（SEP-3415）、クライアントがpollするTasks、Skills登録方法の変更を含む。原典リリースノートで確認済み（2026-12-19確認）。

# Key findings
- Events（SEP-3415）: `ext/events` サブパス経由で提供され、パッケージルートのexportは不変。全体がexperimentalでminor releaseでも変わりうる。購読はwebhook（設定時）→push→pollの優先順。Node用webhook送信はhttps必須、送信ごとにホストを解決し、IANA特殊用途アドレスを拒否、リダイレクト追従なし、5秒で打ち切り。Eventsはプロトコル2026-07-28でのみ提供され、`Mcp-Name` ヘッダが必須になった（2.5.0以前のSDKクライアントは送らないため、サーバーより先にクライアント更新が要る）。
- Tasks: ツールがタスクハンドルを返し、クライアントが `tasks/get` 等でpollする。タスクは作成リクエストのprincipal（既定はOAuthクライアントID＋トークンsubject）に束縛され、タスクアクセスはprincipalのみで、ツールの `scopeChallenge` は再実行されない。`ext/tasks` もexperimental。
- Skills: `SkillsExtension` がサーバー拡張になり、`extensions` オプションで渡す形が正となった。旧 `attach()` は動作するが非推奨。スキル用テンプレートが先に登録されるため、重なるURIテンプレートを持つ場合は登録順の確認が要る。
- 参照サーバーv2.9.0（12-18、実装／セキュリティ修正）: filesystem serverの二次時間DoS（GHSA-rppc-7pwm-qf4p、修正版2.5.0）と、git serverが `ext::` remoteのコマンドライン（トークン含む）をモデルへ返していた問題（GHSA-3vc8-qc33-7g2j、修正版2026.12.18）を修正。everything serverのセッション束縛問題は未修正でv2.10.0予定とされる。CVE IDは付いていない（GHSAのみ）。
- MCP仕様の次版は2027-03-30目標（soft freeze 2027-01-15）とされ、12月に開かれたSEP（SEP-3609、SEP-3635、SEP-3646）はいずれも未マージの提案段階である（二次集計）。

# Implications for agent development
- experimental拡張は版を固定して試す。webhookはSSRF面になるため、https必須・特殊用途アドレス拒否・リダイレクト禁止という既定を自前実装でも踏襲する。
- タスクのprincipal束縛は、非同期作業の認可を「誰の作業か」で引く設計の実例である。

# Relations
- [エージェント標準化まとめ](summary.md)
- [MCP参照サーバーv2.8.0](20261211_mcp-servers-v2-8-0.md)
- [Skills over MCP](20261124_skills-over-mcp.md)

# Citations
- MCP TypeScript SDK 2.6.0 release notes, 2026-12-17. https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol/server%402.6.0
