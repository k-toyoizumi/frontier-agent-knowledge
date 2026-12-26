---
type: Standard Implementation
title: "MCP Python SDK 2.4.0：OAuthクライアント内蔵とSkills公開（暫定API）"
description: "2026-12-18公開（報道では19日付けも）。仕様改訂ではなく実装進展。BrowserAuth等4クラス、mcp[skills]でサーバーがAgent Skillsを公開しSHA-256検証。Python 3.10打ち切り。"
tags: [mcp, sdk, oauth, skills, sep-2640]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: release
    resource: https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0
    title: "MCP Python SDK v2.4.0 release notes"
    last_modified: 2026-12-18
x-pola-company: standard
x-pola-category: agent-standardization
x-pola-published: 2026-12-18
---

# Overview
MCP公式Python SDK 2.4.0が2026年12月18日に公開された（19日付けの報道もあり、日付はリリースノート基準で18日とする）。MCP仕様自体の改訂ではなく実装進展で、現行仕様は2026-07-28のままである。目玉は内蔵OAuthクライアントと、サーバー側のAgent Skills公開である。

# Key findings
- OAuth: 新モジュールmcp.client.oauth。BrowserAuth（CLI・デスクトップ）、OAuthApp（多ユーザーWeb）、ClientCredentialsAuth（サービス）、BearerAuth（既存トークン）の4クラスをClientのauth=に渡す。認可サーバー発見・登録・トークン保存と更新をSDKが担い、旧OAuthClientProviderは非推奨化。既定はメモリ保存、FileOAuthStoreは暗号化保存。
- Skills（暫定・Beta）: mcp[skills]追加でサーバーがツールと並べてAgent Skills（SEP-2640）を公開でき、クライアントは各ファイルのサイズとSHA-256ダイジェストを検証する。APIは2.xマイナーで変わりうる。
- 拡張APIとミドルウェアも暫定。Tasks拡張とDPoPは未実装とリリースノートは明記する。
- Python 3.11以上が必須。3.10環境ではpip/uvが黙って2.3.0を入れ続けるため、「更新したつもりで古いまま」になる点に注意が要る。

# Implications for agent development
- 認可の自前実装（トークン保存・リダイレクト・コールバック）がSDK標準に寄り、MCPサーバー接続の実装差が縮む。一方でSkills等の暫定APIは自前の薄いラッパー越しに使い、バージョンを固定する。
- スキル配布にハッシュ検証が標準で付く形は、供給網攻撃対策の既定として取り込む価値がある。

# Relations
- [エージェント標準化まとめ](summary.md)
- [MCP TypeScript SDK 2.6.0](20261217_mcp-typescript-sdk-2-6-0.md)
- [Skills over MCP実装状況](20261207_skills-over-mcp-implementation-status.md)

# Citations
- Model Context Protocol, "Python SDK v2.4.0 release notes", 2026-12-18. https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.4.0
