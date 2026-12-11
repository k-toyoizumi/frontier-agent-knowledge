---
type: Model Note
title: "MobileLLM-R2: 事後学習は基盤の表現能力を超えない"
description: "2.5Bモデルで、推論データのみ学習ではSWE-Bench 0.0%だが共同学習で27.0%となり、小型エージェントの性能は事前学習のデータ混合でほぼ決まることが示された。"
tags: [meta, on-device, pretraining, distillation]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: mobilellm-r2
    resource: https://arxiv.org/abs/2611.39870v1
    title: "MobileLLM-R2"
    author: Meta
    last_modified: 2026-11-29
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-11-29
---

# Overview
Metaは2026年11月29日にMobileLLM-R2（arXiv:2611.39870）を公開し、11月30日に重みを公開した。2.5Bモデルを1.2Tトークンでゼロから学習したオンデバイス向けモデルである。

# Key findings
- 7.3B以下の評価対象中でAIME'24、LiveCodeBench等で最良、SWE-Bench Verifiedで30.9%（Qwen3.5-2B 15.6%）だった。
- 中核主張は「事後学習は基盤モデルが既に表現できるものを研ぐだけで、表現できない能力は回復しない」。アブレーションでは推論データのみ学習のモデルがSWE-Bench 0.0%、共同学習で27.0%だった。
- 教師はMuse Glimmer 30Bからのon-policy蒸留。重みはFAIR Noncommercial Research Licenseでゲート付き公開され、独立評価はまだない。

# Implications for agent development
- 小型エージェントの性能は事前学習のデータ混合でほぼ決まる。
- 推論能力とエージェント操作能力は別々に測る必要がある。

# Relations
- [モデルと学習まとめ](summary.md)
- [Muse Glimmer 30B](20261019_muse-glimmer-30b.md)

# Citations
- "MobileLLM-R2: Advancing On-Device Language Models from Reasoning to Agents", arXiv:2611.39870, 2026-11-29.
