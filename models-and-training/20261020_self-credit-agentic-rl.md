---
type: Model Note
title: "Self-Credit: 自己要約による長期エージェントRLの信用割り当て"
description: "方策モデル自身の引用付き要約でターン単位の信用割り当てを作り、BrowseComp-Plusで最強ベースライン比+8.5ポイントを得た。"
tags: [meta, rl, credit-assignment, agent]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: self-credit
    resource: https://arxiv.org/abs/2610.28388
    title: "Self-Credit"
    author: Meta
    last_modified: 2026-10-20
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-10-20
---

# Overview
Metaは2026年10月20日の論文（arXiv:2610.28388）で、RLVRの疎な結果報酬から、方策モデル自身の引用付き要約でターン単位の信用割り当てを作り、グループ内再スケーリングで密な教師信号にするSelf-Creditを提案した。

# Key findings
- BrowseComp-PlusでQwen3 8B／32Bのベース比+37.0／+36.2ポイント、最強のエージェントRLベースライン比+8.5／+5.6ポイント。GAIA +4.9、xBench-Deep +4.7だった。

# Implications for agent development
- 長期タスクの失敗帰属を「外部の批評家」ではなく「自己要約＋同グループ比較」で作る設計は、エージェント訓練と自己改善ループの両方に転用できる。

# Relations
- [モデルと学習まとめ](summary.md)
- [Mini-Frontier-Lab](../agent-engineering/20261206_meta-mini-frontier-lab.md)

# Citations
- "Self-Credit: Credit Assignment for Long-Horizon Agentic RL via Intra-group Rescaling", arXiv:2610.28388, 2026-10-20.
