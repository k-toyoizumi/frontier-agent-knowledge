---
type: Model Note
title: "Gemini Robotics 2.5: VLAと身体性ジェイルブレイク評価"
description: "視覚・言語・行動モデルが全身ヒューマノイドまで制御し、身体性に固有のジェイルブレイク評価ASIMOV-Jailbreakが公開された。"
tags: [google, robotics, vla, embodied]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini-robotics-25
    resource: https://deepmind.google/models/gemini-robotics/vla/
    title: "Gemini Robotics VLA"
    author: Google DeepMind
    last_modified: 2026-11-10
x-pola-company: google
x-pola-category: embodied-agents
x-pola-published: 2026-11-10
x-pola-verification: secondary-only
---

# Overview
Google DeepMindは2026年11月10日にGemini Robotics 2.5を発表した。視覚・言語・行動（VLA）モデルで、卓上ロボットから全身ヒューマノイドまで制御し、22自由度の手の器用操作と全身バランス制御を掲げる。

# Key findings
- 企業主張（独立検証なし）では、ApptronikとMercedes-Benzの工場PoCで自動車部品のキッティング成功率96%（Kecskemét、Sindelfingen）。実験室では200超タスクで従来比30〜100%高い成功率、20〜30%高速とされる。
- 安全性の新規ベンチマークASIMOV-Jailbreakを公開し、Gemini 4 Argonが99.5%（従来82%）と報告した。
- ロボット台数、稼働時間、成功の定義は非公開で、96%の独立評価はない。

# Verification status
数値は二次報道経由の企業主張である。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- VLAと推論による操舵（embodied reasoning）の分離と、身体性に固有のジェイルブレイク評価が実務論点になる。
- 工場PoCの成功率は、定義と母数が非公開の場合に割り引いて読む。

# Relations
- [身体性エージェントまとめ](summary.md)
- [Genie 4](20261027_genie-4-world-model.md)

# Citations
- Google DeepMind, Gemini Robotics 2.5, 2026-11-10 (secondary reporting checked 2026-12-12).
