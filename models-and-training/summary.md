---
type: Category Summary
title: "モデルと学習まとめ"
description: "アーキテクチャ、MoE、長文脈、事後学習、推論など、モデル技術そのものに関する知識。"
tags: [models-and-training, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "./20261012_muse-wonder.md"
  - resource: "./20261015_muse-spark-open.md"
  - resource: "./20261208_muse-ember-1-1.md"
  - resource: "./20261017_deepseek-v4-1-flash-1017.md"
  - resource: "./20261125_deepseek-v4-technical-paper.md"
  - resource: "./20261104_kimi-k3-1-pro.md"
  - resource: "./20261116_qwen4-max.md"
  - resource: "./20261123_gpt-6-2-in-chatgpt.md"
  - resource: "./20261201_cellgemma.md"
  - resource: "https://ai.meta.com/resources/models-and-libraries/llama-downloads/"
  - resource: "./20261112_gemini-4-hydrogen.md"
  - resource: "./20261118_gemini-4-neon.md"
  - resource: "./20261110_gemini-4-carbon-model-card.md"
  - resource: "./20261202_gemini-4-audio.md"
  - resource: "./20261019_muse-glimmer-30b.md"
  - resource: "./20261129_mobilellm-r2.md"
  - resource: "./20261112_unbundling-vision-encoding.md"
  - resource: "./20261020_self-credit-agentic-rl.md"
  - resource: "./20260727_kimi-k3-technical-report.md"
  - resource: "./20261204_qwen4-35b-a3b.md"
x-pola-category: models-and-training
x-pola-published: 2026-12-12
---

# Overview
モデルと学習の現在の統合見解である。2026年10〜12月は、各社が「旗艦」「作業用」「開いた重み」「端末内」の階層を明確化し、MoE、長文脈、マルチモーダル、領域別RLと蒸留、量子化認識学習が共通の方向として読み取れる。

# Integrated view
- GoogleはCarbon（旗艦）、Neon（中位）、Hydrogen（高速）の階層と、判定専用モデル、音声モデルを揃えた。ハーネス依存性がモデルカードに数値で示された。
- MetaはMuse Wonderを公式に紹介し、Spark Openを独自ライセンスで配布する。Emberの費用・精度差やWonder最上位版の配布条件は保留。
- DeepSeekは長文脈効率、MoonshotはK3の同時強化学習と注意層の一部更新、Qwenは本体と追加埋め込みを分けて説明した。活性パラメータと総パラメータ、配布形態、運用費用を別列で管理する。
- OpenAIのGPT-6.2は、指示追従の改善とオーバーライド追従の悪化が別軸であることを示した。

# Cross-company comparison
| 観点 | Google | Meta | DeepSeek | Moonshot | Qwen |
|---|---|---|---|---|---|
| 旗艦 | Carbon | Muse Wonder | V4 Pro | K3.1 Pro | Qwen4-Max |
| 開いた重み | Gemma系 | Spark Open、Glimmer | V4系MIT | K3系 | 35B-A3B |
| 効率の核 | 階層化、判定分離 | 蒸留、端末内 | FP4 QAT、KV削減 | Gated DSA、同時RL | n-gram埋め込み、MoE |

# Open questions
- Kimi K3.1 ProのAPI初出日と重みの正確な公開時刻。公式の技術資料はブログと配布カード。
- Qwen4-Maxの地域・入力長別料金と重み配布条件。自社評価は公式発表で確認済み。
- DeepSeek V4論文の初版と後日の報道を区別。V4.1 Proは公式発表を待つ。
- Llama 5は公式モデル一覧と論文・配布先で一次報告を特定できず、未収録を維持する。

# Documents
- [Gemini 4 Hydrogen](20261112_gemini-4-hydrogen.md)
- [Gemini 4 Neon](20261118_gemini-4-neon.md)
- [Gemini 4 Carbonモデルカード](20261110_gemini-4-carbon-model-card.md)
- [Gemini 4 Audio](20261202_gemini-4-audio.md)
- [Muse Wonder](20261012_muse-wonder.md)（draft）
- [Muse Spark Open](20261015_muse-spark-open.md)
- [Muse Glimmer 30B](20261019_muse-glimmer-30b.md)
- [MobileLLM-R2](20261129_mobilellm-r2.md)
- [Muse Ember 1.1](20261208_muse-ember-1-1.md)（draft）
- [視覚エンコーディングの分解](20261112_unbundling-vision-encoding.md)
- [Self-Credit](20261020_self-credit-agentic-rl.md)
- [DeepSeek V4.1-Flash-1017](20261017_deepseek-v4-1-flash-1017.md)
- [DeepSeek V4技術論文](20261125_deepseek-v4-technical-paper.md)
- [Kimi K3技術レポート](20260727_kimi-k3-technical-report.md)
- [Kimi K3.1 Pro](20261104_kimi-k3-1-pro.md)（draft）
- [Qwen4-Max](20261116_qwen4-max.md)
- [Qwen4-35B-A3B](20261204_qwen4-35b-a3b.md)
- [GPT-6.2 in ChatGPT](20261123_gpt-6-2-in-chatgpt.md)
- [CellGemma](20261201_cellgemma.md)（draft）
