---
type: Agent Engineering
title: "Google: Gemini 4とAntigravityによる科学研究の事例"
description: "Lean 4で形式検証した量子メモリ証明、CASP17でAlphaFold 3精度0.66→0.84、シミュレーション高速化PR63件マージ（自己報告）。"
tags: [google, gemini, antigravity, science, formal-verification]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: deepmind
    resource: https://deepmind.google/blog/
    title: "How Gemini 4 is helping scientists accelerate their research"
    author: Google DeepMind
    last_modified: 2026-12-15
x-pola-company: google
x-pola-category: agent-engineering
x-pola-published: 2026-12-15
---

# Overview
Google DeepMindの事例報告（2026年12月15日）。エージェント基盤Antigravity上のGemini 4を科学者が使う事例集で、量子物理、タンパク質構造、酵素設計、オープンソース・シミュレーションを扱う。自己報告であり、個別の査読状況は項目ごとに異なる。

# Key findings
- 量子: 3次元局所量子モデルが熱ノイズと微小な不完全性に耐える族を構成し、Lean 4で形式検証（証明を機械で検査する言語）した。プレプリントで査読前。
- タンパク質: CASP17の難題15件で、Geminiエージェント群が進化的に遠い近縁配列を掘り出してAlphaFold 3への入力を作り、平均TM-score（構造一致度、1が完全一致）を0.66から0.84へ、実験構造に近い予測（0.90以上）を5件から10件へ増やしたと主張。真の構造公開前に実行した点が評価条件として重要。
- 酵素: 800超を設計・実験し、細菌型Rubisco設計約300件の約3分の1が天然酵素より速くCO2変換（最大1.37倍）。植物型とは複雑さが異なり収量への含意は未検証と明記。
- ソフトウェア: 主要シミュレーション8〜9系統へ高速化パッチ63件が上流にマージされ、典型ワークフローの実行時間が平均で最大54%短縮と主張。
- 無料アクセス試行に100か国超・1,800機関超の研究者10,000人超が参加。

# Verification status
DeepMind公式一覧で掲載を確認し、数値は公式発表を転載した複数の二次要約で一致を確認した（2026-12-16）。個別記事URLは未取得のためsourcesは公式一覧を指す。

# Implications for agent development
- 検証可能な成果物（形式証明、実験、PRマージ）とセットの事例は、ベンチマーク主張より信頼の置き方が明確である。エージェント評価でも「外部で検証された成果」を数える。
- 強い専門モデル（AlphaFold 3）の入力準備を汎用エージェントが担う分業は、ツール利用設計の好例である。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- Google DeepMind, "How Gemini 4 is helping scientists accelerate their research", 2026-12-15. https://deepmind.google/blog/
