---
type: External Evaluation
title: "METR Q4 2026能力更新: 時間地平線と検証コスト"
description: "METRは50%時間地平線の倍加が約3.6か月と推定し、検証可能な仕事では人間と同等以上だが、フィードバックのない判断では専門家に劣ると報告した。"
resource: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
tags: [metr, capability, time-horizon]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: metr-q4-2026
    resource: https://metr.org/blog/2026-11-20-q4-2026-capability-update/
    title: "Q4 2026 Capability Update"
    author: METR
    last_modified: 2026-11-20
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-11-20
---

# Overview
METRは2026年11月20日のQ4 2026能力更新で、新スイートTH2（12系統36タスク）とTH1.1を合わせ、50%時間地平線の倍加が約3.6か月と推定した。

# Key findings
- 50%時間地平線はGPT-6 Astra約40時間、Claude Opus 5.5約39時間（信頼区間付き）だった。
- 検証可能な仕事では熟練人間と同等以上だが、経験的フィードバックのない判断では専門家より劣る。
- 対象はOpus 5.5とGPT-6 Astraまでで、11月の新モデルは未評価である。

# Implications for agent development
- 「検証コスト」が能力評価の中心論点になった。成果物の検証可能性をタスク設計に組み込む。
- 判断負荷の高い仕事ほど、人間のレビュー配分を厚くする。

# Relations
- [外部評価まとめ](summary.md)
- [GPT-6.2システムカード](../safety-evaluation/20261117_gpt-6-2-astra-sol-system-card.md)

# Citations
- METR, "Q4 2026 Capability Update", 2026-11-20.
