---
type: Policy Proposal
title: "Anthropic: 独立検証機関（IVO）をフロンティア企業へ常駐させる法制の7原則"
description: "2027年の法制化を促す公式提案。対象はAI収益・開発支出の閾値を超える開発者と10^25 FLOPs超のモデル。アクセス、公開報告、独立性、政府の介入権限を設計する。"
tags: [anthropic, external-evaluation, governance, ivo]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://www.anthropic.com/news/policy-principles-embedded-evaluators
    title: "Policy principles for embedding independent evaluators in frontier AI companies"
    author: Anthropic
    last_modified: 2026-12-15
x-pola-company: anthropic
x-pola-category: external-evaluation
x-pola-published: 2026-12-15
---

# Overview
Anthropicは2026年12月15日、独立検証機関（IVO: independent verification organization）をフロンティアAI企業へ常駐させることを義務づける法制の7原則を公式に発表した。2027年の法制化を政策立案者に促す提案であり、法案そのものではない。同社は既にMETRのチームを社内に常駐させているが、その条件は自社の推奨すべてには一致しないと明記する。同じ日にOpenAIが連邦機関の設立を提案しており、外部評価の制度設計が両社の公式論点になった。

# Key findings
- 対象範囲: AI収益またはAI開発支出の閾値を超えるフロンティア開発者と、10^25 FLOPs（浮動小数点演算回数）超で学習したモデル。Anthropic自身がこの指標を不完全と認める。
- 7原則: (1) 制御喪失、自動化されたAI研究開発（再帰的自己改善を含む）、生物兵器、攻撃的サイバー、重み保全という定義済みの破滅的リスクに集中し、まず制御喪失と自動AI研究開発から始める。(2) IVOは開発者の安全実践を審査し、自らのリスク評価を出す。(3) 政府はIVOの所見に基づいて介入でき、罰金や裁判所命令による制限も可能だが、まず開発者に是正機会を与える。(4) IVOには内部安全担当とほぼ同等のアクセス（内部モデル、計算資源、記録、従業員への任意面談）を与え、機密保護の条件を付ける。(5) 報告は開発者の編集権なしに公開し、秘匿は定義済み事由に限る。(6) IVOは評価対象から独立させ、理想は共同基金と中立な割当、短期的に開発者が選定・支払う場合は利益相反規則を課す。(7) IVOの担い手を増やす政策を併走させる。
- 未解決点: 政府介入の証拠閾値、IVOの質の判定、アクセス・秘匿紛争の裁定は未定と明記される。アライメントのように測定標準がない領域ではIVOの判断は主観的になり、根拠と確信度の明示が求められる。

# Implications for agent development
- 外部評価の設計変数は「誰が払い、誰が選び、何にアクセスでき、公表権を誰が持つか」である。自前の評価委託でも同じ4点を契約で固定する。
- 標準が存在する領域（監視、重み保全）は適合性検証、標準がない領域（アライメント）は根拠付き判断、と評価の型を分ける。
- 企業の自己申告と独立評価を区別する原則が、制度提案の形で公式化された。評価報告を読む際は資金源・アクセス範囲・公表権を必ず確認する。

# Relations
- [外部評価まとめ](summary.md)
- [OpenAI: 人間の制御の速度で進む](../essays-and-philosophy/20261215_openai-advancing-pace-human-control.md)
- [METR: アライメント評価の見分け](20261116_metr-alignment-eval-tells.md)

# Citations
- Policy principles for embedding independent evaluators in frontier AI companies, Anthropic, 2026-12-15, checked 2026-12-18. https://www.anthropic.com/news/policy-principles-embedded-evaluators
