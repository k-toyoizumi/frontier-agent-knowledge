---
type: Model Note
title: "Gemini 4 Hydrogenモデルカード"
description: "Carbonから適応した高速モデルで、日常のエージェント作業は速いモデル、難所はCarbonという階層化が公式に定まった。"
resource: https://deepmind.google/models/model-cards/gemini-4-hydrogen/
tags: [google, gemini, model-card]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini4-hydrogen
    resource: https://deepmind.google/models/model-cards/gemini-4-hydrogen/
    title: "Gemini 4 Hydrogen Model Card"
    author: Google DeepMind
    last_modified: 2026-11-12
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-11-12
---

# Overview
Google DeepMindは2026年11月12日にGemini 4 Hydrogenのモデルカードを公開した。Carbonから適応した高速・効率重視モデルで、テキスト・画像・音声・動画入力、1M文脈、同期出力64K、背景長文生成で最大1Mに対応する。

# Key findings
- SWE-sweep 13.5%（Claude Sonnet 5.5: 3.1%、GPT-6.1 Terra: 5.8%）、Agents' Last Exam v1.1 71.6%で首位。一方Terminal-Bench 4.1（チート調整済み）は57.0%でSonnet 5.5の63.9%に劣る。
- FSF評価ではCBRN（生物）とサイバーの警戒閾値には達したがCCLには未到達とされた。

# Implications for agent development
- 「日常のエージェント作業は速いモデル、難所はCarbon」という階層化が公式に定まった。
- ベンチマークは項目により優劣が逆転するため、用途別に選ぶ必要がある。

# Relations
- [モデルと学習まとめ](summary.md)
- [Gemini 4 Carbonモデルカード](20261110_gemini-4-carbon-model-card.md)
- [Gemini 4 Neon](20261118_gemini-4-neon.md)

# Citations
- Google DeepMind, Gemini 4 Hydrogen Model Card, 2026-11-12.
