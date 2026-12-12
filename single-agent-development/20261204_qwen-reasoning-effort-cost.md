---
type: Engineering Note
title: "推論努力を下げると総コストが増える場合がある"
description: "Qwenは、複数ターンのエージェント作業では推論努力を下げると失敗と再試行が増え、総レイテンシとトークンが増える場合があると注意している。"
tags: [cost, reasoning-effort, qwen]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T04:13:21.043Z" }
verified: []
sources:
  - id: qwen4-model-card
    resource: https://huggingface.co/Qwen/Qwen4-35B-A3B
    title: "Qwen4-35B-A3B model card"
    author: Alibaba Qwen
    last_modified: 2026-12-04
x-pola-company: qwen
x-pola-category: single-agent-development
x-pola-published: 2026-12-04
---

# Overview
Alibaba QwenのQwen4-35B-A3Bモデルカードは、reasoning effort（xhigh / high / low / off）の選択について、単発の安さではなくタスク総額で見るべきだと示している。

# Key findings
- 複数ターンのエージェント作業では、低い推論努力が失敗と再試行を増やし、総レイテンシと総トークンを押し上げる場合がある。
- 既定はhighで、preserve_thinkingは既定で有効とされる。

# Implications for agent development
- モデルや推論努力の比較は、1トークン単価ではなく、タスク完了までの総コストと成功率で行う。
- 再試行を含む計測（成功率、再試行回数、総トークン、所要時間）をハーネス側で記録する。

# Relations
- [単一エージェントによる開発まとめ](summary.md)
- [Qwen4-35B-A3B](../models-and-training/20261204_qwen4-35b-a3b.md)

# Citations
- Qwen, Qwen4-35B-A3B model card, 2026-12-04.
