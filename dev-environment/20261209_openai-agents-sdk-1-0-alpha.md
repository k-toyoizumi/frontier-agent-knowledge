---
type: Playbook
title: "OpenAI Agents SDK 1.0 alpha: Codex統合と既定値変更"
description: "ハーネスがコンパイル済みエンジンへ移り、max_turns既定の無制限化など暴走コストに直結する既定変更が入った。"
tags: [openai, sdk, dev-environment, codex]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: openai-agents-sdk-alpha
    resource: https://github.com/openai/openai-agents-python/releases
    title: "OpenAI Agents SDK releases"
    author: OpenAI
    last_modified: 2026-12-09
x-pola-company: openai
x-pola-category: dev-environment
x-pola-published: 2026-12-09
x-pola-verification: secondary-only
---

# Overview
OpenAI Agents SDK 1.0 alpha系（alpha.1: 2026年11月20日〜alpha.6: 12月9日）は、Codexをモデルプロバイダとして組み込む大きな移行である。安定版は0.26.1（11月30日、PyPI）で、alphaはGitHub配布のみである。

# Key changes
- alpha.1（11月20日）: Codex Core（rust-v0.166.0）をPyO3で内蔵し、同一エージェント定義をResponses APIとCodexで実行時選択可能にした。
- alpha.2（11月23日）: ResumableSession（履歴と承認待ちを一体保存）、チェックポイント形式1.24への移行（読み手先行アップグレード推奨）。
- alpha.3（12月2日）: ルートimportでCodexループが既定化し、旧Pythonループはclassicへ。alpha.4（12月4日）: サンドボックス内MCP、A2Aクライアント、Redisチェックポイント、ツールポリシー、OpenTelemetry。
- alpha.6（12月9日）: エージェント単位のプロバイダ選択、ChatGPTログイン、サーバー管理履歴。破壊的変更として `max_turns` 既定が10から無制限へ変わった。

# Verification status
GitHubリリースの二次要約で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- ハーネスがコンパイル済みエンジンへ移る流れである。チェックポイント形式の移行は読み手先行で行う。
- `max_turns`無制限化のような既定変更は暴走コストに直結するため、SDK更新時は既定値差分を必ず確認し、明示的に上限を設定する。

# Relations
- [開発環境への適用まとめ](summary.md)
- [開発環境ベースライン](20261212_dev-environment-baseline-v1.md)
- [A2Aの現状](../agent-standardization/20261208_a2a-status.md)

# Citations
- OpenAI Agents SDK releases (openai-agents-python), alpha.1-alpha.6, 2026-11-20 to 2026-12-09 (secondary summary checked 2026-12-12).
