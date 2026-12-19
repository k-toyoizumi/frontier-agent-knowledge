---
type: Category Summary
title: "身体性エージェントまとめ"
description: "ワールドモデル、ロボット制御（VLA）、シミュレーション環境、身体性に固有の安全性に関する知識。"
tags: [embodied-agents, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:55:00+09:00 }
verified: []
x-pola-category: embodied-agents
x-pola-published: 2026-12-12
---

# Overview
身体性エージェントの現在の統合見解である。ワールドモデル（Genie 4）とVLAロボット制御（Gemini Robotics 2.5）が、シミュレーション訓練と実機制御の両輪として進んでいる。

# Integrated view
- Genie 4は音声を同時生成するワールドモデルで、エージェント訓練・評価環境としての利用が明示された。ただし物理的正確さの保証はなく、視覚ドリフトと物体永続性が未解決である。
- Gemini Robotics 2.5はVLAで全身ヒューマノイドまで制御し、身体性に固有のジェイルブレイク評価ASIMOV-Jailbreakを公開した。工場PoCの成功率は定義と母数が非公開である。
- Claude Fable 5.2のRoboDojo Sim改善（27.6%から64.9%）のように、シミュレーション指標はフロンティアモデルの能力評価にも組み込まれている。

# Evaluation principles
- シミュレーション結果と実機結果は分けて扱い、成功の定義と母数を明記する。
- 身体性に固有の安全性（物理的危害、ジェイルブレイクによる危険動作）は、テキスト安全性とは別に評価する。

# Open questions
- ワールドモデルの物理的一貫性が、実機転移の予測に使える水準か。
- ロボットPoCの独立評価と、成功定義の標準化。

# Documents
- [Genie 4](20261027_genie-4-world-model.md)
- [Gemini Robotics 2.5](20261110_gemini-robotics-2-5.md)
- [Alibaba: HappyOyster 1.5（対話型ワールドモデル）](20261215_alibaba-happyoyster-1-5.md)
- [Google: Gemini Helium＋Antigravityロボティクスプラグイン](20261218_gemini-helium-antigravity-robotics.md)
- [Anthropic Model Hardware Standard: Armとの共同開発拡張](20261216_anthropic-model-hardware-standard-arm.md)
