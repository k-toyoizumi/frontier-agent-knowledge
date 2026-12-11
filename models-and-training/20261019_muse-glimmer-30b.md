---
type: Model Note
title: "Muse Glimmer 30B: オンデバイス向けエージェントモデル"
description: "30Bのオンデバイス向けエージェントモデルがApache 2.0で公開され、端末内エージェント路線の中核となった。"
resource: https://ai.meta.com/research/publications/muse-glimmer-30b-an-on-device-agentic-model/
tags: [meta, on-device, agent, apache-2.0]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: muse-glimmer
    resource: https://ai.meta.com/research/publications/muse-glimmer-30b-an-on-device-agentic-model/
    title: "Muse Glimmer 30B"
    author: Meta AI
    last_modified: 2026-10-19
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-10-19
---

# Overview
Metaは2026年10月19日に「Muse Glimmer 30B: An On-Device Agentic Model」を公開した。30Bパラメータ、知覚エンコーダ付き、Apache 2.0で公開されたオンデバイス向けエージェントモデルである。

# Key findings
- 多段階推論、ツール利用、失敗回復を単一モデルに統合し、消費者ハードウェアでローカル実行を狙う。
- 同規模帯（Gemma4-31B、Qwen3.6-27B）比でツール利用・多段階計画・エージェントタスク完了の最先端を主張するが、具体的な数値表は今回確認できていない。

# Implications for agent development
- MobileLLM-R2の教師でもあり、Metaの「端末内エージェント」路線の中核である。Apache 2.0のため自前組み込みの自由度が高い。

# Relations
- [モデルと学習まとめ](summary.md)
- [MobileLLM-R2](20261129_mobilellm-r2.md)

# Citations
- Meta AI, "Muse Glimmer 30B: An On-Device Agentic Model", 2026-10-19.
