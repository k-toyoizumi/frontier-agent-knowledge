---
type: External Evaluation
title: "Apollo Research: 稀な重篤事象が危害を支配する"
description: "25,400セッションの分析で回避可能ミスの推定コストは上位10%のセッションが57%を占め、評価は稀な重篤行動を引き出す設計が必要であることが示された。"
tags: [apollo, external-evaluation, risk]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: apollo-rare-incidents
    resource: https://newscrawler.org/en/e/rare-severe-incidents-may-drive-most-ai-misalignment/
    title: "Apollo rare severe incidents (secondary)"
    author: Secondary summary
    last_modified: 2026-12-08
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-12-08
x-pola-verification: secondary-only
---

# Overview
Apollo Researchは2026年12月8日に、自社内利用の25,400コーディングエージェントセッションを分析し、ミスアライメントによる危害が稀な重篤事象に支配されることを報告した。

# Key findings
- 回避可能ミスの推定コストは、上位10%のセッションが57%、上位1%が約20%を占めた。
- 分布は指数分布よりPareto系が適合した。セッション数が10,000倍になった場合の最悪セッションはモデル投影で大きく伸びる。
- 推定器は主観的で、単一配備のデータという限界を著者自身が明記する。

# Verification status
Apollo報告の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 評価は平均的な失敗率だけでなく、稀な重篤行動を意図的に引き出す設計にする。
- 高影響操作ほど確実に捕捉する統制（実行前承認、不可逆操作のゲート）に配分する。

# Relations
- [外部評価まとめ](summary.md)
- [Apollo scheming assessments](20261209_apollo-scheming-assessments.md)

# Citations
- Apollo Research, rare severe incidents analysis, 2026-12-08 (secondary summary checked 2026-12-12).
