---
type: Governance Note
title: "Anthropic: フロンティアを緩める（Pace the Frontier Part 2）"
description: "Anthropicは次期モデルの事前学習を6週間延期し、新モデルを将来モデルの能力向上研究に使わない14日ルールを導入した。"
tags: [governance, anthropic, policy]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: pace-frontier-2
    resource: https://darioamodei.com
    title: "We Must Pace the Frontier, Part 2"
    author: Dario Amodei
    last_modified: 2026-11-30
x-pola-company: anthropic
x-pola-category: safety-evaluation
x-pola-published: 2026-11-30
x-pola-verification: secondary-only
---

# Overview
Dario Amodeiは2026年11月30日に「We Must Pace the Frontier, Part 2」を公開した。次期フロンティアモデルの事前学習を11月から1月へ少なくとも6週間延期する理由は、重み保護のセキュリティとアライメント品質の改善であり、事案対応ではないと明言した。

# Key findings
- 新ルールとして、フロンティアを進めるモデルの学習後14日間、そのモデルを将来モデルの能力向上研究に使わない（安全・セキュリティ研究は除外）。
- 法制提案として、60〜90日の待機期間、リスク評価義務、第三者監査、常駐評価者、能力閾値による訓練・配備の停止など5原則を示した。

# Verification status
エッセイの正確なURLパスを検索で確定できず、内容は二次引用で補完した。原典URLの確定が残るため `draft` とする。

# Implications for agent development
- 「新モデルで次モデルを作る」ループに意図的な遅延を入れる運用は、自社エージェント開発でも採用可能な統治パターンである。
- 自主14日と提案60〜90日の差は、自己規制の限界を示す。

# Relations
- [安全性評価まとめ](summary.md)
- [Anthropic Model 7リスク更新](20261210_anthropic-model-7-risk-update.md)

# Citations
- Dario Amodei, "We Must Pace the Frontier, Part 2", 2026-11-30 (secondary citation checked 2026-12-12).
