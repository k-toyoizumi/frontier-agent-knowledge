---
type: Standard Note
title: "Anthropic Model Hardware Standard: Armとの共同開発拡張"
description: "物理デバイスを単一インターフェースで操作する共有仕様をフリート規模と低電力デバイスへ拡張。研究プレビューのまま。"
tags: [anthropic, hardware, standard, arm]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://www.anthropic.com/physical-ai
    title: "Anthropic Physical AI / Model Hardware Standard"
    last_modified: 2026-12-16
x-pola-company: anthropic
x-pola-category: embodied-agents
x-pola-published: 2026-12-16
---

# Overview
Anthropicは2026年12月16日、Model Hardware Standard（MHS）のArmとの共同開発拡張を発表した。MHSはAIエージェントが物理デバイスを単一インターフェースで安全に操作するための共有仕様で、2026-08-27に研究プレビューを開始した。Armが主要共同開発者となり、HHMI Janeliaとともに、単体デバイスからネットワーク上の大規模フリート（工場内の異メーカー製ロボット・カメラの発見と協調操作）へ、また温度センサ内チップ級の低電力・低メモリデバイスまで拡張する。

# Key findings
- 核はデバイスごとの安全上限と、所有者が許可する操作範囲の制御である。
- Infineon、NXP、Universal Robots、AWS、Oracle等の対応・検討が名指しされているが、研究プレビューのままで、オープンソース化の時期は未定（Armは2027年上半期に続報と発言）。導入台数等の実績数値は未公表。仕様の存在と実装・採用は分けて読む。

# Implications for agent development
- 「所有者が許可する操作範囲」を仕様側に置く設計は、エージェント認可をデバイス側で強制する形であり、ソフトウェア側の権限モデルと対になる。

# Relations
- [身体性エージェントまとめ](summary.md)

# Citations
- Anthropic, "Advancing the Model Hardware Standard with Arm", 2026-12-16. https://www.anthropic.com/physical-ai
