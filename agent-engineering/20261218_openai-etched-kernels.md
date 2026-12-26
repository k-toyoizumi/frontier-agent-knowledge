---
type: Research Note
title: "OpenAI×Etched：未見チップ向けカーネルを28時間でroofline 97%へ"
description: "2026-12-18発表。学習データにないアーキテクチャの文書だけからKimi-K3 Gated MLAカーネルを作成・最適化。自己報告で、使用モデル・絶対性能・計算量は未公表。"
tags: [openai, etched, kernel, inference, hardware]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://openai.com/index/faster-inference-with-etched/
    title: "From better models to faster inference with Etched"
    last_modified: 2026-12-18
x-pola-company: openai
x-pola-category: agent-engineering
x-pola-published: 2026-12-18
---

# Overview
OpenAIは2026年12月18日、推論専用チップのEtchedとの協業結果を発表した。Etchedのアーキテクチャとプログラミング環境はモデルの学習データに含まれておらず、文書だけを与えて推論ソフトウェアを書かせた、とOpenAIは主張する。roofline（計算量とメモリ帯域から決まる性能上限の見積もり）の97%は「チップ全体が最大性能の97%で動く」意味ではなく、当該カーネルが上限見積もりに近いという意味である。

# Key findings
- Kimi-K3 Gated MLAカーネルをゼロから作成し、28時間でroofline 97%へ最適化。参照実装とのコサイン類似度0.999超。
- 専門家とエージェントが最適化済みのKimi-K3-2.8T実装から、チップあたりprefillスループットを30時間で14.2%改善（コサイン類似度0.999超）。
- DeepSeek-V3.1 671Bのdecodeは同時実行数1で27%、16で49%、256で116%改善（KLダイバージェンス0.015以下）。Kimi KDA decodeカーネルは同時実行数8で専門家基準比21.25%改善。
- 未公表: 使用したOpenAIモデル名、絶対スループット・レイテンシ、28〜30時間の計算量、製品・価格・配備時期。すべてOpenAIの自己報告で、独立再現はない。

# Implications for agent development
- 「文書を読んで未見の対象へ適応し、実測フィードバックで反復する」長期タスクの実例。カーネル最適化のように測定が決定的な領域では、エージェントの反復が人間の専門家基準を超えうる。
- 相対改善率だけでは配備判断ができない。絶対値・計算量・モデル名の欠落を明記して読む。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- OpenAI, "From better models to faster inference with Etched", 2026-12-18. https://openai.com/index/faster-inference-with-etched/
