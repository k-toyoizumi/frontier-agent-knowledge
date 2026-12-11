---
type: Model Note
title: "DeepSeek V4技術論文: FP4 QATと学習安定化"
description: "学習後期のFP4量子化認識学習と、損失スパイク対策のAnticipatory RoutingとSwiGLU Clampingが報告された。"
tags: [deepseek, moe, quantization, training]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: deepseek-v4-paper
    resource: https://www.thenextgentechinsider.com/pulse/deepseek-releases-v4-technical-paper-detailing-fp4-qat-and-training-stability
    title: "DeepSeek V4 technical paper (secondary)"
    author: Secondary reporting
    last_modified: 2026-11-25
x-pola-company: deepseek
x-pola-category: models-and-training
x-pola-published: 2026-11-25
x-pola-verification: secondary-only
---

# Overview
DeepSeekのV4技術論文は2026年11月下旬に報道された。V4-Proは1.6T総量・49Bアクティブ、32T超トークンで事前学習され、圧縮注意2種で1M文脈を実現し、MITで公開されたとされる。

# Key findings
- 学習後期にMoE専門家重みへFP4量子化認識学習（QAT）を適用し、品質低下を抑えつつメモリを削減した。
- 損失スパイク対策としてAnticipatory Routing（本体とルータの更新をずらす）とSwiGLU Clamping（線形経路±10、ゲート最大10）を導入した。
- 1M文脈のFLOPsはV3.2比でV4-Pro 27%、V4-Flash 10%。KVキャッシュは各10%、7%である。

# Verification status
論文PDFの直接URLを検索で確認できず、二次報道に基づく。原典確認が残るため `draft` とする。

# Implications for agent development
- 量子化を学習に組み込む設計は、自前運用時のメモリ見積りと品質の両方に効く。
- 巨大MoEの安定化手法は、学習側の失敗モード対策として記録価値がある。

# Relations
- [モデルと学習まとめ](summary.md)
- [DeepSeek V4.1-Flash-1017](20261017_deepseek-v4-1-flash-1017.md)

# Citations
- DeepSeek V4 technical paper, reported 2026-11 (secondary reporting checked 2026-12-12).
