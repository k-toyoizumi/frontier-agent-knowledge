---
type: Model Note
title: "Gemini 4 Neonモデルカード: ハーネス依存性の実証"
description: "同一モデル・同一ベンチマークでGoogleのハーネス39.0%と中立ハーネス12.8%の3倍差がモデルカード自体に示された。"
resource: https://deepmind.google/models/model-cards/gemini-4-neon/
tags: [google, gemini, model-card, harness]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini4-neon
    resource: https://deepmind.google/models/model-cards/gemini-4-neon/
    title: "Gemini 4 Neon Model Card"
    author: Google DeepMind
    last_modified: 2026-11-18
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-11-18
---

# Overview
Google DeepMindは2026年11月18日にGemini 4 Neonのモデルカードを公開した。Carbon適応の中位モデルで、価格は$3/$15（入出力100万トークン）、文脈全体で均一料金である。

# Key findings
- AA Index v5.0.1で61（Opus 5.5: 59、GPT-6.2 Sol: 57）、GraphWalks（256K〜1M）95.2%、AutomationBench 56.3%、HLE-Diamond 71.3%。
- SWE-sweepはGoogleのAntigravityハーネスで39.0%、中立なmini-SWEハーネスでは12.8%と、同一モデル・同一ベンチマークで3倍差があった。
- FSF判定はArgonから引き継ぎで、Neon固有の新規テストはなし（MCC閾値未満のため）。サイバー評価はCWE-Bench v2 70.7%、SEC-bench Pro 90.5%、WebExploitBench 51.3%。

# Implications for agent development
- ハーネス依存性がモデルカード自体に数値で示された。モデル選定は「モデル×ハーネス×タスク総コスト」で行うべきである。
- 判定の引き継ぎ（Argon→Neon）は、派生モデルで新規テストが省略される条件として確認する。

# Relations
- [モデルと学習まとめ](summary.md)
- [ハーネスが安全性を変える](../safety-evaluation/20261206_agent-harness-safety-effect.md)
- [Gemini 4 Hydrogen](20261112_gemini-4-hydrogen.md)

# Citations
- Google DeepMind, Gemini 4 Neon Model Card, 2026-11-18.
