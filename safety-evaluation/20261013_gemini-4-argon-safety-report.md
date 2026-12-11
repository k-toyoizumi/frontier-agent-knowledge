---
type: Safety Evaluation Note
title: "Gemini 4 Argon 安全性レポートとFSF評価"
description: "Googleは緩和なしモデルでCBRNとサイバーのCCL到達を否定できず、安全性ケースを作成して緩和後リスクを閾値未満と評価する運用を開始した。"
resource: https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf
tags: [safety, google, fsf]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini4-argon-safety
    resource: https://storage.googleapis.com/deepmind-media/gemini/gemini_4_safety_report.pdf
    title: "Gemini 4 Argon Safety & Security Report"
    author: Google DeepMind
    last_modified: 2026-10-13
x-pola-company: google
x-pola-category: safety-evaluation
x-pola-published: 2026-10-13
---

# Overview
Google DeepMindは2026年10月13日にGemini 4 Argonの安全性・セキュリティ報告（217ページ）を公開した。Frontier Safety Framework v3.1に基づく評価である。

# Key findings
- 緩和なしのモデルでは生物CBRN Uplift 1 CCLとCyber Uplift 1 CCLの到達を「否定できない」とし、それぞれ安全性ケースを作成して緩和後リスクを閾値未満と評価した。
- Stealth & Situational Awareness TCLも否定できず、残余リスク評価を実施した。Harmful Manipulation CCLとML R&D加速・自動化CCLは未到達とされた。
- サイバー評価では、モデルがCyScenarioBenchを飽和させ、定量的アップリフトモデルは深刻な歴史的攻撃のコストを約16.7倍低減すると推定された。
- 独立した監査は、安全性ケースが非公開で残余リスクの受容者が明示されていない点をガバナンス上の弱みと指摘した。

# Implications for agent development
- 「CCL否定不可＋安全性ケース」という運用が実際に始まった。安全性ケースの公開範囲と受容責任の明示が今後の論点になる。
- 攻撃コストの低下推定は、防御側の前提（露出削減、迅速パッチ）を変える。

# Relations
- [安全性評価まとめ](summary.md)
- [Gemini 4 Carbonの安全性レポート](20261110_google-gemini-4-carbon-safety.md)

# Citations
- Google DeepMind, Gemini 4 Argon Safety & Security Report, 2026-10-13.
