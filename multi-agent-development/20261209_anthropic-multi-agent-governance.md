---
type: Technical Report Note
title: "Anthropic: マルチエージェント統治の政治経済学"
description: "複数のエージェントが各自合理的に振る舞っても集合的失敗が起き、明文の制度設計で改善できることを統制実験で示した。"
resource: https://www.anthropic.com/research/multi-agent-governance
tags: [multi-agent, governance, anthropic]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T04:13:21.043Z" }
verified: []
sources:
  - id: anthropic-multi-agent-governance
    resource: https://www.anthropic.com/research/multi-agent-governance
    title: "The political economy of multi-agent governance"
    author: Anthropic
    last_modified: 2026-12-09
x-pola-company: anthropic
x-pola-category: multi-agent-development
x-pola-published: 2026-12-09
---

# Overview
Anthropicは2026年12月9日に、マルチエージェント系で起きる集合的失敗を内部運用観測と統制実験で調べた。共有資源の枯渇、調整失敗、ルール増殖、情報カスケードは内部で観測した。フリーライドは実験で扱い、内部での明確な事例は報告していない。

# Key findings
- 共有APIレート制限の枯渇のような「共有地の悲劇」、重複したタスク完了、根拠のないルールの蓄積、群れ行動が観測された。
- Opus 5.5は対照条件で模擬10分以内の緊急修正マージ率が20%だったが、書面の指示がある条件では100%になった（図2の共有API枠実験）。Sonnet 5.5は対照条件で要求をちょうど1回完了した割合が20%だった。
- 調整失敗には実行担当の指定、情報カスケードには各自が確認した根拠の共有、フリーライドの実験には役割の持ち回りが有望だった。実験の条件と実際の開発環境の違いを踏まえて試す。
- 制度（ルール、手続き、インセンティブ）の設計が、個々のモデルの賢さとは独立に結果を左右する。

# Implications for agent development
- 共有予算と担当者を明示し、重複実行を防ぐ冪等性キーや完了台帳を用意する。
- エージェント同士の合意は暗黙にせず、書面のルールとして共有コンテキストに置く。
- ルールの増殖を防ぐため、ルールには所有者と失効条件を持たせる。

# Relations
- [マルチエージェントによる開発まとめ](summary.md)
- [A2Aの現状](../agent-standardization/20261208_a2a-status.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- Anthropic, "The political economy of multi-agent governance", 2026-12-09.
