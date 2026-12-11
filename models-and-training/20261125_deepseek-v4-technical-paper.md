---
type: Model Note
title: "DeepSeek V4技術論文: FP4 QATと学習安定化"
description: "DeepSeek V4の原論文v1は4月26日付で、11月25日は初出日として使えない。"
tags: [deepseek, moe, quantization, training]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://arxiv.org/pdf/2606.19348"
  - resource: "https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro"
x-pola-company: deepseek
x-pola-category: models-and-training
x-pola-published: 2026-04-26
x-pola-verification: primary-scoped
---

# 要点

DeepSeek V4の原論文v1は4月26日付で、11月25日は初出日として使えない。

論文のAnticipatory Routingは損失スパイク時の対処でSwiGLU Clampingも併記。§5.2.1のFP4量子化認識学習は事後学習のMoE専門家が対象。V4-Proは総1.6T・活性49B。

## 根拠と関連文書

[資料1](https://arxiv.org/pdf/2606.19348) ・ [資料2](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/models-and-training/20261125_deepseek-v4-technical-paper.md)

- [モデルと学習まとめ](summary.md)
- [DeepSeek V4.1-Flash-1017](20261017_deepseek-v4-1-flash-1017.md)
