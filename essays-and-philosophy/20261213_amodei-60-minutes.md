---
type: Essay Note
title: "Amodei「60 Minutes」インタビュー：作り方は分かっても中身は分からない"
description: "2026-12-13放送。モデルは設計ではなく育てるもの、速度は人間が追える範囲へ、外部評価と規制への支持。インタビュー発言であり公式文書ではない。"
tags: [anthropic, amodei, interview, pace, interpretability]
status: stable
stale_after: 2027-01-15T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-15T08:35:00+09:00 }
verified: []
sources:
  - id: usatoday
    resource: https://www.usatoday.com/story/tech/2026/12/14/dario-amodei-ai-systems-60-minutes/93231360007/
    title: "Anthropic CEO: We don't know how AI works"
    author: USA Today
    last_modified: 2026-12-13
x-pola-company: anthropic
x-pola-category: essays-and-philosophy
x-pola-published: 2026-12-13
x-pola-voice: interview
---

# Overview
Anthropic CEOのDario Amodeiが2026年12月13日放送のCBS「60 Minutes」（聞き手Ross Douthat）で、モデルの不透明性と開発速度について語った。立場はインタビュー発言（x-pola-voice: interview）であり、Anthropicの公式文書ではない。ただし同社のリスク更新（Model 7、事前学習延期）と同時期の発言として、速度への態度を読む材料になる。

# Key findings
- 「モデルは橋を設計するのではなく植物を育てるように作られる。内部で何が起きているか分からない」ことが安全性の懸念の源泉だと述べた。
- AIが次世代モデル開発を速める割合は、2年前の約5%、1年前約10%、半年前は20〜30%程度という見積もりを示した（逐語録で確認、本人の見積もり、測定方法は未公表）。10年以内にAIが人類を滅ぼす確率10%超という研究者の見解には「ずっと低い」と答えた。
- 開発速度は人間が追跡・理解できる範囲に保つべきで、政府や企業が状況に応じて速度を調整できる仕組みや、リスク評価・外部評価者を含む規制を支持した。
- 現時点で「危険すぎて出せないモデル」はないと述べた。一方で放送翌日にModel 7のリスク評価が公表され、内部展開の拡大停止と次期事前学習の2027年1月への延期が示された（既収録）。

# Verification status
2026-12-24解除。CBS逐語録の全文転載複数件で発言を確認し、20〜30%の時期を「半年前」へ訂正。

# Implications for agent development
- 「中身が分からない」前提では、内部理解に頼らず、外部からの監視・評価・停止可能性で安全を担保する設計が中心になる。
- 速度の自己申告（5%→20〜30%）は、AISIのAI R&D自動化の透明性ベストプラクティスが求める定量開示の実例として検証対象になる。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Anthropic RSIワーキングペーパー](20261210_anthropic-rsi-working-paper.md)

# Citations
- USA Today, "Anthropic CEO: We don't know how AI works", 2026-12-14. https://www.usatoday.com/story/tech/2026/12/14/dario-amodei-ai-systems-60-minutes/93231360007/
