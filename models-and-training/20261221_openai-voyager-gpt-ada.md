---
type: Technical Report Note
title: "OpenAI VoyagerとGPT-Ada: 審査制のフロンティア早期アクセス"
description: "2026-12-21発表。選定組織のみ、チップ設計・カーネル・ロボット等。Critical（サイバー）/High（生物化学・自己改善）評価。"
tags: [frontier, 2026-12]
status: stable
stale_after: 2027-03-22T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-22T08:35:00+09:00 }
verified: []
sources:
  - id: primary-reporting
    resource: https://uni-sine.com/articles/ai/openai-launches-voyager-gpt-ada
    title: "OpenAI launches Voyager and GPT-Ada"
    last_modified: 2026-12-21
x-pola-company: openai
x-pola-category: models-and-training
x-pola-published: 2026-12-21
---

# Overview
OpenAIは2026年12月21日、未公開フロンティア能力への審査制早期アクセス「Voyager」と初モデルGPT-Adaを発表した。一般公開・ChatGPT提供・価格・日程は未発表。数値はOpenAI自己報告とパートナー証言中心で独立検証なし。

# Key findings
- 用途別に選定組織へCodex/API/パートナープラットフォームで提供予定。提携先としてAMD、Shopify、Higgsfield、Epic Games、Diode Computersが報じられる。
- チップ設計: 64bit RISC-Vコアで最大推論時90%が全基準達成、参照比推定5.0倍スループット。SemiAnalysis GDPx 37.1（persistent、Fable 5.2の15.6比）と主張。
- 約70エージェント協調で2日でJavaScriptエンジン構築等の事例。Preparedness評価はサイバーCritical、生物化学とAI自己改善High（GPT-6.3 Astraと同格）。

# Implications for agent development
- フロンティア能力の配布が「公開か非公開か」から用途審査・パートナー限定へ細分化。能力評価はアクセス条件とセットで読む。
- マルチエージェント事例は統制条件（監視・停止・権限）が未公表のため、再現可能な設計知見としては未確認。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- OpenAI 2026-12-21発表を伝える複数報道。
