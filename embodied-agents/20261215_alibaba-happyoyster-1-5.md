---
type: Model Release
title: "Alibaba: HappyOyster 1.5（対話型ワールドモデル）"
description: "生成中の場面へテキスト指示で介入できるリアルタイムワールドモデル。720p・3分超、応答約1秒は企業主張（二次情報、draft）。"
tags: [alibaba, world-model, embodied]
status: draft
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://newshot.cc/article/20261215/alibaba-releases-world-model-happyoyster-1-5-with-real-time-text-command
    title: "Alibaba Releases World Model HappyOyster 1.5 (secondary)"
    last_modified: 2026-12-15
x-pola-company: alibaba-qwen
x-pola-category: embodied-agents
x-pola-published: 2026-12-15
---

# Overview
Alibabaが2026年12月15日に発表したワールドモデル（Qwen言語モデルとは別系統）。テキスト・画像・音声入力で音声付き720p動画をリアルタイム生成し、生成途中でテキスト指示により人物・行動・場面を変更できる。

# Key findings
- 企業主張: テキスト指示から画面応答まで約1秒、移動・視点操作約0.5秒、連続生成3分超、異なる視点の構造を同一3D座標系へ固定する時空間記憶。APIは近日で最大10分とされる。
- パラメータ数、文脈長、ベンチマーク、価格、重み公開の有無は未公表。独立検証なし。

# Verification status
Alibaba提供文の転載を含む二次情報に基づくdraft。公式原典確認待ち。

# Implications for agent development
- ワールドモデルは「観測→予測→介入」の対話速度が評価軸になる。ロボット制御への転用は別途検証が要る。

# Relations
- [身体性エージェントまとめ](summary.md)

# Citations
- 二次報道: https://newshot.cc/article/20261215/alibaba-releases-world-model-happyoyster-1-5-with-real-time-text-command （2026-12-15）
