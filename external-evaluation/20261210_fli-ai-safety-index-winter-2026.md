---
type: Technical Report Note
title: "FLI AI Safety Index Winter 2026: 全社C以下、上位3社も後退"
description: "11社を38指標で採点。Anthropic C(2.20)、Google DeepMind D+(1.66)、OpenAI D+(1.58)。証拠は2026-11-03までで12月の事象を含まない。"
tags: [fli, safety-index, governance]
status: stable
stale_after: 2027-03-26T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-26T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://futureoflife.org/ai-safety-index-winter-2026/
    title: "AI Safety Index Winter 2026"
    last_modified: 2026-12-10
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-12-10
---

# Overview
Future of Life Institute（FLI）のAI Safety Index Winter 2026（2026年12月公表、収録漏れ補完）。11社を6領域38指標で、独立レビュアー7名が採点した。証拠は2026-11-03までの公開資料と企業アンケート（回答5社）で、12月のモデル発表や統制評価は含まれない。企業の主張の真偽をFLIは独立検証できないと明記する。

# Key findings
- Anthropic C・2.20（夏C+から低下）、Google DeepMind D+・1.66（Cから）、OpenAI D+・1.58（Cから、最大の低下で3位へ）。Meta D・1.12、Alibaba D・1.02、Moonshot AI D-・0.85、DeepSeek D-・0.72。
- 実存的安全性（制御喪失を防ぐ計画の有無）では全社D-以下。定量的な制御喪失防止計画を持つ会社はないとFLIは評価する。
- 採点は絶対基準（GPA換算、A+=4.3）で、相対順位と絶対水準を分けて読む必要がある。

# Implications for agent development
- 外部評価は証拠カットオフ日を必ず確認する。本指数は12月のMETR統制評価やOpus 5.6、EIM1事象を反映していないため、現時点の姿として引用しない。
- 自己申告ベースのガバナンス評価と、METRのような実地の敵対的評価は補完関係にある。

# Relations
- [外部評価まとめ](summary.md)
- [METR: Anthropic統制・監視評価](20261222_metr-anthropic-control-assessment.md)

# Citations
- Future of Life Institute, AI Safety Index: Winter 2026. https://futureoflife.org/ai-safety-index-winter-2026/
