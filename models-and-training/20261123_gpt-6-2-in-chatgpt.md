---
type: Model Note
title: "GPT-6.2 in ChatGPT: オーバーライド追従の回帰"
description: "OpenAIの上書き指示への追従試験はGPT-6 Solの60.6%からGPT-6.2 Solの48.6%へ低下した。"
tags: [openai, model, instruction-following]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf#page=23"
x-pola-company: openai
x-pola-category: models-and-training
x-pola-published: 2026-11-23
x-pola-verification: primary-scoped
---

# 要点

OpenAIの上書き指示への追従試験はGPT-6 Solの60.6%からGPT-6.2 Solの48.6%へ低下した。

システムカードのsteerability図で10月7日版と11月23日版を比較。既定動作と明示指示が衝突する条件に限り、一般的な指示追従率と分ける。

## 根拠と関連文書

[資料1](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf#page=23) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/models-and-training/20261123_gpt-6-2-in-chatgpt.md)

- [モデルと学習まとめ](summary.md)
- [GPT-6.2システムカード](../safety-evaluation/20261117_gpt-6-2-astra-sol-system-card.md)
