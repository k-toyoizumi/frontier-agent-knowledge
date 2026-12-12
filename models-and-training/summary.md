---
type: Category Summary
title: "モデルと学習まとめ"
description: "アーキテクチャ、MoE、長文脈、事後学習、推論など、モデル技術そのものに関する知識。"
tags: [models-and-training, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:55:00+09:00 }
verified: []
x-pola-category: models-and-training
x-pola-published: 2026-12-12
---

# Overview
モデルと学習の現在の統合見解である。2026年10〜12月は、各社が「旗艦」「作業用」「開いた重み」「端末内」の階層を明確化し、MoE、長文脈、マルチモーダル、領域別RLと蒸留、量子化認識学習が共通の方向として読み取れる。

# Integrated view
- GoogleはCarbon（旗艦）、Neon（中位）、Hydrogen（高速）の階層と、判定専用モデル、音声モデルを揃えた。ハーネス依存性がモデルカードに数値で示された。
- Metaは閉じたフロンティア（Muse Wonder）、開いた大型MoE（Spark Open）、端末内（Glimmer、MobileLLM-R2）、安価な作業用（Ember）の四層を示した。小型モデルの性能は事前学習のデータ混合でほぼ決まる。
- 中国勢は、DeepSeekが同一API名の重み差し替えと検索API、MoonshotがK3.1 Proの同時RL、Qwenが「旗艦は閉じ、小型は開く」二層戦略を示した。量子化認識学習（FP4、MXFP4/8）が各社で共通する。
- OpenAIのGPT-6.2は、指示追従の改善とオーバーライド追従の悪化が別軸であることを示した。

# Cross-company comparison
| 観点 | Google | Meta | DeepSeek | Moonshot | Qwen |
|---|---|---|---|---|---|
| 旗艦 | Carbon | Wonder Full（APIなし） | V4 Pro | K3.1 Pro | Qwen4-Max（閉） |
| 開いた重み | Gemma系 | Spark Open、Glimmer | V4系MIT | K3系 | 35B-A3B |
| 効率の核 | 階層化、判定分離 | 蒸留、端末内 | FP4 QAT、KV削減 | Gated DSA、同時RL | n-gram埋め込み、MoE |

# Open questions
- Kimi K3.1 Proの技術レポート原典と日付の確定。
- Qwen4オープンウェイトの他サイズと、Qwen4-Maxの技術開示範囲。
- DeepSeek V4技術論文の原典確認と、V4.1 Proの公式発表の有無。
- Llama 5技術レポートの公式確認（二次情報のみで未収録）。

# Documents
- [Gemini 4 Hydrogen](20261112_gemini-4-hydrogen.md)
- [Gemini 4 Neon](20261118_gemini-4-neon.md)
- [Gemini 4 Carbonモデルカード](20261110_gemini-4-carbon-model-card.md)
- [Gemini 4 Audio](20261202_gemini-4-audio.md)
- [Muse Wonder](20261012_muse-wonder.md)
- [Muse Spark Open](20261015_muse-spark-open.md)
- [Muse Glimmer 30B](20261019_muse-glimmer-30b.md)
- [MobileLLM-R2](20261129_mobilellm-r2.md)
- [Muse Ember 1.1](20261208_muse-ember-1-1.md)
- [視覚エンコーディングの分解](20261112_unbundling-vision-encoding.md)
- [Self-Credit](20261020_self-credit-agentic-rl.md)
- [DeepSeek V4.1-Flash-1017](20261017_deepseek-v4-1-flash-1017.md)
- [DeepSeek V4技術論文](20261125_deepseek-v4-technical-paper.md)
- [Kimi K3技術レポート](20260727_kimi-k3-technical-report.md)
- [Kimi K3.1 Pro](20261104_kimi-k3-1-pro.md)
- [Qwen4-Max](20261116_qwen4-max.md)
- [Qwen4-35B-A3B](20261204_qwen4-35b-a3b.md)
- [GPT-6.2 in ChatGPT](20261123_gpt-6-2-in-chatgpt.md)
- [CellGemma](20261201_cellgemma.md)
- [GPT-6.3 Astra](20261211_gpt-6-3-astra.md)
- [Gemini Transcribe 1](20261210_gemini-transcribe-1.md)
- [Qwen-SVG](20261209_qwen-svg.md)
- [Meta脳モデル](20261210_meta-brain-models.md)
- [TorchTitan×Vera Rubin](20261210_meta-torchtitan-vera-rubin.md)
- [AlphaFold KinomeとCANOS](20261210_google-alphafold-kinome-canos.md)
