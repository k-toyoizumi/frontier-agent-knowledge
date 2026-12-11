---
type: Model Note
title: "Kimi K3技術レポート: 効率を狙う3T級MoE"
description: "Kimi K3は2.8TパラメータのオープンウェイトMoEで、KDA、Attention Residuals、Stable LatentMoEによりK2比約2.5倍のスケーリング効率を主張する。"
tags: [kimi, moonshot, moe, rl, distillation]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: kimi-k3-report
    resource: https://arxiv.org/abs/2607.24653
    title: "Kimi K3: Open Frontier Intelligence"
    author: Moonshot AI Kimi Team
    last_modified: 2026-07-27
x-pola-company: moonshot
x-pola-category: models-and-training
x-pola-published: 2026-07-27
---

# Overview
Moonshot AIのKimi K3技術レポート（arXiv:2607.24653、2026年7月27日）は、2.8T総パラメータ、104Bアクティブ、1M文脈、ネイティブ視覚を持つオープンウェイトのエージェント向けモデルを記述する。2026年12月時点でもMoonshotの技術的基準として参照される。

# Key findings
- Kimi Delta Attention（KDA）とAttention Residuals（AttnRes）を基盤とし、Stable LatentMoEで896専門家中16を活性化する。K2比で約2.5倍のスケーリング効率を主張する。
- 事後学習では、一般・一般エージェント・コーディングエージェントの3領域×推論努力3段階の9専門家をRLで鍛え、multi-teacher on-policy distillation（MOPD）で統合する。
- 長期コーディングとエージェント型知識労働を主用途とし、BrowseComp 91.2などの企業報告ベンチマークを示す。ハーネスによりスコアが大きく変わる点も明記される。

# Implications for agent development
- 「領域×努力水準で専門家を分け、蒸留で統合する」事後学習は、単一RLの万能化より制御しやすい設計として参考になる。
- エージェント評価はモデル単体ではなく、ハーネス込みで測る必要がある。

# Relations
- [モデルと学習まとめ](summary.md)
- [エージェント工学まとめ](../agent-engineering/summary.md)

# Citations
- Kimi Team, "Kimi K3: Open Frontier Intelligence", arXiv:2607.24653, 2026-07-27.
