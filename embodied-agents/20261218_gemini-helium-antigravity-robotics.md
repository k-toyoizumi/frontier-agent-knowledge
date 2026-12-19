---
type: Embodied Agents
title: "Google: Gemini Helium＋Antigravityロボティクスプラグイン"
description: "計画・制御、シミュレーション、ハードウェア設計、人間-ロボット相互作用の4系統。数値はすべてGoogle自社テストで条件付き。"
tags: [google, robotics, antigravity, skills]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://developers.googleblog.com/go-agentic-across-robotics-domains-with-gemini-helium-and-google-antigravity/
    title: "Go agentic across robotics domains with Gemini Helium and Google Antigravity"
    last_modified: 2026-12-18
x-pola-company: google
x-pola-category: embodied-agents
x-pola-published: 2026-12-18
---

# Overview
Googleは2026年12月18日、Gemini HeliumとAntigravityのロボティクスプラグイン群を発表した。プラグインは4系統: Robotics Planning & Control（ロボット立ち上げ、ChArUcoキャリブレーション、システム同定）、Robotics Simulation（MuJoCo Studio内蔵、到達可能性・衝突・重力安定性の検証、RLポリシー作成）、Robotics Hardware Design（3Dプリント可能な治具・グリッパの共同設計とMuJoCo検証、STL/3MFと `SKILL.md` を出力）、Human-Robot Interaction（短い人物動画からMuJoCo検証済みジェスチャ生成）。スキルはApache 2.0でGitHub公開。対応はSO-101、I2RT YAM、Franka Research 3 (FR3 Duo) の立ち上げ改善＋XLeRobot追加。

# Key findings
- 数値はすべてGoogle自社テストで独立再現なし。実機制御タスク1件でHydrogen＋旧プラグイン比、最大55%高速・トークン最大58%削減。ChArUcoでカメラ再投影誤差最大51%削減、SysIDで保持データの関節追跡誤差最大24%削減（ロボットアーム1台）。ハードウェア21タスクのベンチマークでプラグイン併用時の合格率71%→100%、壁時計時間71%削減、出力トークン76%削減。タスク一覧・手法の詳細は未公表で、「最大」「1タスク」「1台」という条件付きの数値である。
- ハードウェア設計の出力に `SKILL.md` が含まれる点は、身体性ワークフローへスキル形式が入り込んだ事例である。

# Implications for agent development
- 物理作業の前にシミュレーション検証（到達可能性・衝突・安定性）を挟む構成は、不可逆な実世界行動への決定論的チェックとして転用できる。

# Relations
- [身体性エージェントまとめ](summary.md)
- [Gemini Helium](../models-and-training/20261218_gemini-helium.md)

# Citations
- Google Developers Blog, 2026-12-18. https://developers.googleblog.com/go-agentic-across-robotics-domains-with-gemini-helium-and-google-antigravity/
