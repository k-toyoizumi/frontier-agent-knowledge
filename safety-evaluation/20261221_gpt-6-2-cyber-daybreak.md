---
type: Technical Report Note
title: "GPT-6.2 CyberとDaybreak: 審査制サイバーモデル"
description: "2026-12-21発表。Daybreak Red選定顧客のみ。ExploitBench Plus 82.7%（OpenAI公表、独立検証なし）。"
tags: [frontier, 2026-12]
status: stable
stale_after: 2027-03-22T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-22T08:35:00+09:00 }
verified: []
sources:
  - id: primary-reporting
    resource: https://uni-sine.com/articles/computer-science/openai-launches-gpt-6-2-cyber
    title: "OpenAI launches GPT-6.2 Cyber"
    last_modified: 2026-12-21
x-pola-company: openai
x-pola-category: safety-evaluation
x-pola-published: 2026-12-21
---

# Overview
OpenAIは2026年12月21日、脆弱性発見・悪用・パッチと自パッチへの攻撃検証に特化したGPT-6.2 Cyberを発表した。GPT-6.2 Astraに追加訓練し拒否を減らした版とされ、Daybreak Red選定顧客のみAPI/Codex/Bedrockで利用可能。価格未公表。

# Key findings
- ExploitBench Plus（Chromeレンダラで既知脆弱性を任意コード実行へ）43/52=82.7%、GPT-6.3 Astra 71.2%、Gemini Titanium 63.5%はOpenAI図表の値で独立検証なし。条件差に注意。
- Daybreak Red全顧客にはGPT-6.3 Astraの低拒否版、Blueには旧モデル低拒否版を拡大。2027年にBlue拡大計画。
- 内部試験で発見したとされる製品名は非公表で外部検証不能。

# Implications for agent development
- 防御用に拒否を下げるモデルは、審査・監視・用途限定が安全策の本体。ベンチ単体で安全性を判断しない。
- Google Titanium（12-16）に続く審査制サイバーモデル競争。比較は同一条件の独立評価待ち。

# Relations
- [安全性評価まとめ](summary.md)

# Citations
- OpenAI 2026-12-21発表とシステムカードを伝える報道。
