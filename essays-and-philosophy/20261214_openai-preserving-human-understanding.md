---
type: Essay
title: "OpenAI: 超知能の時代に人間の理解を保つ"
description: "完全な再帰的自己改善は追求しないと明言。理解可能性への投資、人間の説明責任、RSIの人間主導を約束する公式エッセイ。"
tags: [openai, essay, rsi, human-understanding, governance]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: openai
    resource: https://openai.com/index/preserving-human-understanding/
    title: "Preserving human understanding in the age of superintelligence"
    author: Kai Chen and OpenAI
    last_modified: 2026-12-14
x-pola-company: openai
x-pola-category: essays-and-philosophy
x-pola-published: 2026-12-14
x-pola-voice: official
---

# Overview
OpenAI公式エッセイ（アライメント責任者Kai Chen名義、2026年12月14日、原典確認2026-12-16）。委任が依存に変わり人間の独立した判断が痩せることを問題とし、「理解を保つためなら遅い進歩も受け入れる」と述べる。思想文書であり、主張は技術レポートと外部評価で検証してから設計判断に使う。

# Key findings
- 完全な再帰的自己改善（AIが後継モデルを設計・学習・採用し人間が選別しない閉ループ）は追求しないと明言。RSIチームはResearch Intelligenceへ改名（二次報道）。
- 研究投資: 弱い監督下の学習（より弱いAIや人間が評価できる成果物）、可読性と伝達、推論時計算拡大の透明性、解釈可能性と監視、研究監督ツール。
- 人間の説明責任: 安全ケースの人間著者と明示的レビュー、担当者の宣誓（attestation）、大規模学習前に人間責任者が証拠を提示し専門家の質問に答える。
- AIが生産できるものと人間が理解・検証できるものの差を測るベンチマークが必要で、減速・停止の判断材料にすべきだとする。ただし閾値の数値や外部レビューの仕組みは示されていない。
- 未解決の問いとして、誰の理解が必要か、専門性の維持、理解から民主的統制への接続を挙げる。

# Verification status
原典全文を2026-12-16に確認した。翌12月15日にOpenAIが連邦機関による能力上限と安全チェックポイントを提案したと複数報道があるが、公式原典は未取得のため本文には含めない。

# Implications for agent development
- 「人間が承認した」だけでなく、承認者が証拠を説明でき反証条件を言えるかを運用条件にする。Anthropicの判断研究（専門家の86%がエージェントの傾きに従う）と併せると、承認の独立性設計が要る。
- 理解可能性の差を測る指標は、監視可能性（METR）と並ぶ評価軸になりうる。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Anthropic: エージェントが専門家の判断を形作る](../alignment/20261215_anthropic-agents-judgment-calls.md)

# Citations
- Kai Chen and OpenAI, "Preserving human understanding in the age of superintelligence", 2026-12-14. https://openai.com/index/preserving-human-understanding/
