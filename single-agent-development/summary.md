---
type: Category Summary
title: "単一エージェントによる開発まとめ"
tags: [single-agent-development, summary]
status: stable
generated: { by: process:chatgpt-codex, at: "2026-12-12T04:13:21.043Z" }
verified: []
sources:
  - resource: ./20261204_qwen-reasoning-effort-cost.md
  - resource: ./20261206_meta-mini-frontier-lab.md
---

# 適用範囲

1つのエージェントが計画・実装・検証を担当する開発。独立した読み取りやツール呼び出しを並行実行する場合も、判断と成果物の統合を1つのエージェントが担うならこちらで扱う。

# 実務への適用

- 完了条件を小さく切り、変更した部分と直接の依存だけを検証する。同じ原因で失敗が続く場合は、結果と仮説を記録して方針を見直す。Mini-Frontier-Labの再試行傾向は観察結果であり、方針転換の効果は対象タスクで検証する。
- モデル、推論努力、ハーネスは、成功率、やり直し、所要時間、完了までの総費用をそろえて比較する。

# 文書

- [推論努力と完了までの総コスト](20261204_qwen-reasoning-effort-cost.md)
- [Mini-Frontier-Lab](20261206_meta-mini-frontier-lab.md)

# 関連カテゴリ

- [マルチエージェントによる開発](../multi-agent-development/summary.md)
- [共通のエージェント工学](../agent-engineering/summary.md)
