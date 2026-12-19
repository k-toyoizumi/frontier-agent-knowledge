---
type: Security Note
title: "PostHog: MCPサーバー起点の侵害開示"
description: "MCPサーバーのバグから内部サービスへ横移動し、平文で送られていた第三者AIプロバイダキー329件等が閲覧された。封じ込めと平文秘密の混入が教訓。"
tags: [security, mcp, incident, containment]
status: stable
stale_after: 2027-01-13T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-13T09:00:00+09:00 }
verified: []
sources:
  - id: posthog
    resource: https://posthog.com/blog/posthog-attack-dec-2026.md
    title: "PostHog got attacked. Here's what we're doing about it"
    author: PostHog
    last_modified: 2026-12-11
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-11
---

# Overview
PostHogは2026年12月11日に侵害を開示した。2026年12月6〜8日、攻撃者がPostHogのMCPサーバーのバグで内部サービスへリクエストを送り、廃止済み内部エンドポイントのSQLインジェクション等を連鎖させて内部システムへ侵入した。平文で送られていた第三者AIプロバイダキー329件（Google 250、OpenAI 26、Anthropic 25等）と顧客321名の氏名・メールが閲覧された。PostHogはMCPサーバーから内部システムへのアクセスを遮断し、キー類の取り込み時マスキング等を実施したと公表した。CVE番号は公表されていない。

# Key findings
- MCPサーバーのバグの技術的詳細（SSRFか否か等）は公式には未開示である。確認できるのは「MCPサーバーが内部サービスへ到達できた」ことと「廃止済みエンドポイントが残っていた」ことの連鎖である。
- 漏れたキーの大半は利用者が平文で送っていた第三者プロバイダキーであり、トレース等への平文秘密混入が被害を拡大した。

# Implications for agent development
- MCPサーバーの到達可能範囲（封じ込め）を最小化し、内部システムへの経路をネットワーク層で遮断する。廃止済みエンドポイントは削除する。
- ログ・トレース・ツール出力に平文の資格情報を混ぜない。取り込み時マスキングと秘密検出を入れる。
- 自分のキーが第三者サービス経由で漏れる前提で、キーには利用上限と監視を付け、ローテーション手順を用意する。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [MCP CVE続報](20261209_mcp-cve-kong-circleci.md)
- [MCP参照サーバーv2.8.0](../agent-standardization/20261211_mcp-servers-v2-8-0.md)

# Citations
- PostHog, "PostHog got attacked. Here's what we're doing about it", 2026-12-11. https://posthog.com/blog/posthog-attack-dec-2026.md
