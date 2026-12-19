---
type: Governance Note
title: "Anthropic: フロンティアを緩める（Pace the Frontier Part 2）"
description: "Anthropicは次期モデルの事前学習を6週間延期し、新モデルを将来モデルの能力向上研究に使わない14日ルールを導入した。"
tags: [governance, anthropic, policy]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://darioamodei.com/post/we-must-pace-the-frontier-part-2
    title: "We Must Pace the Frontier, Part 2"
    author: Dario Amodei
    last_modified: 2026-11-30
  - id: pace-frontier-2
    resource: https://darioamodei.com
    title: "We Must Pace the Frontier, Part 2"
    author: Dario Amodei
    last_modified: 2026-11-30
x-pola-company: anthropic
x-pola-category: safety-evaluation
x-pola-published: 2026-11-30
---

# Overview
Dario Amodeiは2026年11月に「We Must Pace the Frontier, Part 2」を公開した（原典ページの日付表記は「November 2026」のみで、11月30日は二次報道による。2026-12-17原典確認）。次期フロンティアモデルの事前学習を11月から1月へ少なくとも6週間延期する理由は、重み保護のセキュリティとアライメント品質の改善であり、事案対応ではないと明言した。

# Key findings
- 新ルールとして、フロンティアを進めるモデルの学習後14日間、そのモデルを将来モデルの能力向上研究に使わない（安全・セキュリティ研究は除外）。
- 法制提案として、60〜90日の待機期間、リスク評価義務、第三者監査、常駐評価者、能力閾値による訓練・配備の停止など5原則を示した。

# Verification status
2026-12-17に原典確認: darioamodei.com/post/we-must-pace-the-frontier-part-2 で、事前学習の少なくとも6週間延期（11月→1月、事案対応ではないと明言、1月時点で不十分なら延長）、14日ルール（実験として採用、安全・セキュリティ研究は除外）、法制5原則（リスク評価、政府・第三者の検査と阻止権限、常駐評価者、60〜90日の待機、能力閾値による停止）を確認し、draftを解除した。あわせて新フロンティアモデルの一般公開一時停止と内部配備の遅延も原典で確認した。

# Implications for agent development
- 「新モデルで次モデルを作る」ループに意図的な遅延を入れる運用は、自社エージェント開発でも採用可能な統治パターンである。
- 自主14日と提案60〜90日の差は、自己規制の限界を示す。

# Relations
- [安全性評価まとめ](summary.md)
- [Anthropic Model 7リスク更新](20261210_anthropic-model-7-risk-update.md)

# Citations
- Dario Amodei, "We Must Pace the Frontier, Part 2", November 2026. https://darioamodei.com/post/we-must-pace-the-frontier-part-2 (checked 2026-12-17)
