---
type: Model Note
title: "GPT-6.2 in ChatGPT: オーバーライド追従の回帰"
description: "指示追従は改善したが、ユーザーの明示的オーバーライドへの追従は60.6%から48.6%へ悪化し、別軸で測る必要がある。"
tags: [openai, model, instruction-following]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gpt62-chatgpt
    resource: https://deploymentsafety.openai.com
    title: "GPT-6.2 in ChatGPT system card"
    author: OpenAI
    last_modified: 2026-11-23
x-pola-company: openai
x-pola-category: models-and-training
x-pola-published: 2026-11-23
x-pola-verification: secondary-only
---

# Overview
OpenAIは2026年11月23日に、Chatタブ向けに調整したGPT-6.2 SolをPlus〜Enterpriseへ展開した（Work/Codexは不変）。システムカードが公開された。

# Key findings
- 画像理解47.4%から71.7%、困難な指示追従62.5%から78.1%、専門家級タスク52%から65%、BrowseComp 54.4%から64.5%へ改善した（GPT-6比、企業報告）。
- 回帰として、ユーザーの明示的オーバーライドへの追従が60.6%から48.6%へ悪化した（87件、最低推論・ツール無効条件）。既定の両論併記等を上書きしにくくなった。
- サイバーはSEC-Bench Pro 88.34%、ExploitBench V8で平均クレジット100%、Chromeレンダラ任意コード実行60%。生物はウイルス学トラブルシューティング58.2%だった。
- GPT-5.6 Sol/Terraは2026年12月23日にChat/Work/Codexから退役予定である。

# Verification status
システムカードの正確なURLを検索で取得できなかった。原典URLの確定が残るため `draft` とする。

# Implications for agent development
- 指示追従の改善とオーバーライド追従の悪化は別軸であり、エージェント用途では後者を個別に測る必要がある。
- モデル退役日は移行計画に直結する。

# Relations
- [モデルと学習まとめ](summary.md)
- [GPT-6.2システムカード](../safety-evaluation/20261117_gpt-6-2-astra-sol-system-card.md)

# Citations
- OpenAI, "GPT-6.2 in ChatGPT" system card, 2026-11-23 (URL pending confirmation).
