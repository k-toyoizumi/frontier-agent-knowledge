---
type: Technical Report Note
title: "Anthropic: AIがAI研究をどう変えているか（社内測定）"
description: "AI R&Dの約51%がAutomation Level 4以上（11月下旬）。研究者のエージェント支出は中央値で1月の約100倍。自己測定で未校正と明記。"
tags: [anthropic, ai-rd, automation, measurement]
status: stable
stale_after: 2027-03-23T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-23T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://growthengineer.ai/news/anthropic-says-ai-now-leads-about-half-of-its-ai-research-work
    title: "Anthropic says AI now leads about half of its AI research work (secondary)"
    last_modified: 2026-12-22
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-21
---

# Overview
Anthropicが2026-12-21に公表したとされる社内測定「How AI is changing AI research」の記録。公式原典URLは依然未確定だが、全文転載（aifeed.cc）と複数の二次整理で数値・留保が一致したため2026-12-24にdraft解除。引用は転載経由である旨を維持。542のワークストリームをEpoch AIのAutomation Level（AL0〜AL5）で評価するR&D Automation Indexが基盤。

# Key findings
- AL4（人間が方向付けと監督、AIが大半を実行）以上の割合は2月の1%未満、8月の26%から11月下旬に約51%へ。AL5（完全自律）のワークストリームはない。
- 課題種別では10月時点で分析78%・構築74%がAL4以上なのに対し、意思決定（何に取り組むか）は14%。明確な課題ほど自動化が進み、曖昧な課題ほど人間が残る。
- 研究者1人あたりのエージェント支出（API定価換算、28日平均）の中央値は1月約197ドルから11月約23,000ドルへ約100倍。90パーセンタイルは中央値の11倍まで開いた。内部モデルの価格換算次第で増加率は60〜350倍の幅があるとされる。
- 内部エージェントがマージしたコード変更の割合は11月30日に96.4%。貢献者あたりコード量は2021〜2024年平均の約150倍（量の指標で質ではない、と明記）。
- リスク緩和業務のAL4以上は10月で37%と、モデル開発の58%より自動化が遅れている。
- 留保: データ収集と評価の多くをClaudeエージェントと分類器が行い、人間評価者との校正は未実施。推定は近似として扱うよう明記されている。

# Verification status
2026-12-24解除。全文転載と複数二次整理で一致。anthropic.com正確URLは未確定のままで、原典URL確定時は差し替える。

# Implications for agent development
- 自動化は「実行」から進み「決定」は最後に残る。エージェント設計でも、方向付けと出荷判断を人間に残し、実行を委ねる分界が実証と合う。
- 支出の集中（上位が中央値の11倍）は、コスト管理を平均でなく分布で見る必要を示す。
- リスク緩和の自動化が開発より遅れる構造は、監視側の能力不足が律速になるというMETR報告と整合する。

# Relations
- [エージェント工学まとめ](summary.md)
- [Anthropicチーム拡大の実証](20261215_anthropic-scaling-agents.md)

# Citations
- Anthropic, "How AI is changing AI research", 2026-12-21（原典URL未確定、二次情報経由）。
