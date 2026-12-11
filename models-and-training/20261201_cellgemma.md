---
type: Model Note
title: "CellGemmaの用途と検証範囲"
description: "Google DeepMindはCellGemmaを細胞応答予測と仮想スクリーニングに位置づける。"
tags: [google, gemma, ai-for-science, biology]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf"
  - resource: "https://deepmind.google/models/gemma/cellgemma/"
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-01
x-pola-verification: partial
---

# 要点

Google DeepMindはCellGemmaを細胞応答予測と仮想スクリーニングに位置づける。

旧稿のROC-AUC値と指標逆転は一次論文で照合できず、採用を保留する。

一次論文の要旨では、32の保持条件における差分発現の相関で、到達可能な信号の49%を回復した。集団平均ベースラインは33%、比較した広範囲対応の既報モデルの最高値は31%。この比較の対象は当該指標であり、全指標・全分割での優位性は未確認。モデルに基づく候補選択と前向き試験は、仮想スクリーニングの順位を臨床効果と区別する例である。

## 根拠と関連文書

[資料1](https://deepmind.google/models/gemma/cellgemma/) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/models-and-training/20261201_cellgemma.md)

- [モデルと学習まとめ](summary.md)
