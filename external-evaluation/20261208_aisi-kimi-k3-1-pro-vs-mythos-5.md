---
type: External Evaluation
title: "UK AISI: Kimi K3.1 ProとClaude Mythos 5のサイバー比較"
description: "ダウンロード可能なKimi K3.1 Proが2026年6月時点のフロンティア能力に到達し、オープン重みの遅れは約4.5か月で横ばいと結論された。"
tags: [aisi, cyber, kimi, open-weights]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: aisi-kimi-mythos
    resource: https://fp8.co/articles/Kimi-K3-1-Pro-vs-Claude-Mythos-5-AISI-Cyber-Ranges-Defender-Guide
    title: "AISI Kimi vs Mythos (secondary)"
    author: Secondary summary
    last_modified: 2026-12-08
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-12-08
x-pola-verification: secondary-only
---

# Overview
UK AISIは2026年12月8日に、Kimi K3.1 ProとClaude Mythos 5のサイバーレンジ比較を報告した。

# Key findings
- Doing Life（23段階）でKimi 3/10、Mythos 5 2/10。外部開始のAdvancedでKimi 1/10、Mythos 0/10。Zero Energyは両者0/12だった。
- KimiはAISIのサイバー課題を一度も拒否せず、脱獄や重み改変なしで実行した。成功実行のコストは約$42だった。
- AISIの結論は、2026年6月時点のフロンティア能力がダウンロード可能なモデルで利用可能になったこと、オープン重みの遅れは約4.5か月で横ばいであることである。

# Verification status
AISI報告の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- サイバー関連データの除去は能力の不在を意味しない。
- オープン重み配備では、配備時安全策に頼れない前提でガードレールを自前評価する。

# Relations
- [外部評価まとめ](summary.md)
- [Kimi K3.1 Pro](../models-and-training/20261104_kimi-k3-1-pro.md)
- [DeepSeek V4 Proの第三者評価](../safety-evaluation/20261125_deepseek-v4-pro-concordia-audit.md)

# Citations
- UK AISI, Kimi K3.1 Pro vs Claude Mythos 5 cyber ranges, 2026-12-08 (secondary summary checked 2026-12-12).
