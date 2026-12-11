---
type: Model Note
title: "視覚エンコーディングの分解: 事前学習は不要、専用容量は必須"
description: "生涯計算量を揃えた比較で、事前学習済み視覚エンコーダは不要だが専用視覚容量は必須であり、融合内配置で初回トークン時間を短縮できることが示された。"
tags: [meta, multimodal, architecture]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: unbundling-vision
    resource: https://unbundling.github.io/static/pdf/unbundling.pdf
    title: "Unbundling Multimodal Vision Encoding"
    author: Meta FAIR / NYU
    last_modified: 2026-11-12
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-11-12
---

# Overview
Meta FAIRとNYUは2026年11月12日の論文（arXiv:2611.17334）で、視覚エンコーダの3要素（事前学習の視覚事前知識、専用視覚容量、融合前配置）を、全モデルを共通データでゼロから学習し生涯計算量を揃えて切り分けた。

# Key findings
- 事前学習は不要で、共同学習したエンコーダが事前学習済みと同等だった。
- 専用視覚容量は必須で、エンコーダなしはVQAで約3倍の計算が要り、1.7Bでは39.0%対44.4%と5.4ポイント劣った。
- 視覚容量をバックボーン前段8層（28層中）に融合内配置すると、融合前エンコーダと同等性能で初回トークンまでの時間を短縮した。

# Implications for agent development
- マルチモーダル設計の常識（事前学習済みエンコーダを付ける）が、計算量を正しく数えると成り立たない。アーキテクチャ比較では生涯計算量の会計が必須になる。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- "Unbundling Multimodal Vision Encoding", arXiv:2611.17334, 2026-11-12.
