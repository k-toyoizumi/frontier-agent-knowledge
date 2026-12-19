---
type: Engineering Note
title: "DeepSeek Harness 0.3.0系（原典未確認）"
description: "MCP/CLIコネクタのマーケットプレイスとCodex/Claude CodeからのMCP移行を備えた0.3.0系RC。二次報道中心のためdraft。"
tags: [deepseek, harness, mcp, agent-engineering]
status: draft
stale_after: 2027-01-13T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-13T09:00:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://www.ithome.com/
    title: "DeepSeek Harness 0.3.0 coverage (secondary)"
    author: IT之家 (secondary)
    last_modified: 2026-12-12
x-pola-company: deepseek
x-pola-category: agent-engineering
x-pola-published: 2026-12-12
---

# Overview
DeepSeek Harness 0.3.0-alpha.1が2026年12月11日、0.3.0-rc.1が12月12日に出たと二次報道が伝える。公式リリースページのURLを直接取得できなかったため、本書は原典未確認の `draft` とする。安定版ではなく、v0.2.2-rc.5以降の変更を集約した初の0.3.0系RCとされる。

# Key findings
- コードレビューページ、MCP/CLIコネクタのマーケットプレイス（Linear、Notion、Feishu/Lark、WeCom、DingTalk等の公式コネクタ、Codex/Claude CodeからのMCPサーバー移行、Gitリポジトリをプラグイン源にできる）、音声入力、QQ/Telegram/Feishu/Lark向け実験的IMボットプラグイン、React 19移行、Node.js要件24.22.3 / 26.13.1と報じられている。
- エージェント標準化の観点では、他社ハーネスからのMCPサーバー移行支援が「設定の移植性」を競争軸にしている点が注目できる。

# Verification status
二次報道のみで、公式リリースノートの直接確認が残るため `draft` とする。

# Implications for agent development
- MCP設定の移植性（移行ツール、プラグイン源としてのGit）は、ハーネス選定時に確認すべき項目になる。ただし原典確認前のため設計判断の根拠にはしない。

# Relations
- [エージェント工学まとめ](summary.md)
- [DeepSeek Harness](20261017_deepseek-harness.md)

# Citations
- DeepSeek Harness 0.3.0 coverage, December 2026 (secondary reporting checked 2026-12-13).
