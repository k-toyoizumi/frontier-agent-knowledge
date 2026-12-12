---
type: Category Summary
title: "マルチエージェントによる開発まとめ"
tags: [multi-agent-development, summary]
status: stable
generated: { by: process:chatgpt-codex, at: "2026-12-12T04:13:21.043Z" }
verified: []
sources:
  - resource: ./20261204_ai-agents-self-govern.md
  - resource: ./20261209_anthropic-multi-agent-governance.md
---

# 適用範囲

複数のエージェントへ独立した判断や作業を委任し、成果を合流させる開発。分割可能な作業や独立レビューで、分担の利益が合流と調整の費用を上回るか確認する。

# 実務への適用

- 担当者と書き込み範囲、合流時の検証担当、共有予算を決める。先行作業が必要な場合は依存関係を明示する。
- 共有資源の枯渇、ルール増殖、調整失敗、情報カスケード、フリーライドを個別に点検する。Anthropicの内部観測と統制実験は区別する。レビューでは結論に加えて、各担当が直接確認した根拠を残す。
- 単一構成と比較するときは同じ完了条件を用い、合流・レビュー・重複実行も所要時間と費用に含める。

# 文書

- [AI Agents Can Self-Govern](20261204_ai-agents-self-govern.md)
- [Anthropicのマルチエージェント統治](20261209_anthropic-multi-agent-governance.md)

# 関連カテゴリ

- [単一エージェントによる開発](../single-agent-development/summary.md)
- [共通のエージェント工学](../agent-engineering/summary.md)
