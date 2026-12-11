---
type: Model Note
title: "Genie 4: 音声を同時生成するワールドモデル"
description: "ワールドモデルが生成コンテンツからエージェント訓練・評価環境へ用途を広げているが、物理的正確さの保証はない。"
resource: https://deepmind.google/models/model-cards/genie-4/
tags: [google, world-model, embodied, simulation]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: genie-4
    resource: https://deepmind.google/models/model-cards/genie-4/
    title: "Genie 4 Model Card"
    author: Google DeepMind
    last_modified: 2026-11-18
x-pola-company: google
x-pola-category: embodied-agents
x-pola-published: 2026-10-27
---

# Overview
Google DeepMindは2026年10月27日にGenie 4を発表し、11月18日にモデルカードと提供を開始した。音声（音楽・環境音・対話）を世界と同時に生成するネイティブマルチモーダルなワールド生成モデルで、Gemini Omni Flash基盤、Geminiが推論とリアルタイム操舵を担う。

# Key findings
- 720p・最大24fpsのリアルタイム映像と同期音声を生成する。公式ページでは連続対話は「約1分程度」とされ、二次報道の2〜3分という数字とは食い違う。
- ロボット／エージェントの訓練環境としての利用が明示された。Gemini 4 Argonが多段階計画を作り、テキストキャプションとしてGenie 4へ渡す実験例が示された。
- 限界として、長時間での視覚ドリフト、物体永続性、複雑な物理、可読テキスト、長期一貫性が未解決と明記される。

# Implications for agent development
- ワールドモデルが「生成コンテンツ」から「エージェント訓練・評価環境」へ用途を広げている。
- 物理的正確さの保証はないため、実ロボット指標の代替にはならない。シミュレーション結果は実機評価と分けて扱う。

# Relations
- [身体性エージェントまとめ](summary.md)
- [Gemini Robotics 2.5](20261110_gemini-robotics-2-5.md)

# Citations
- Google DeepMind, Genie 4 model card, 2026-11-18.
