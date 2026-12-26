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

- 2026-12-14、DeepSeek-V4.1-Flash-1214（MIT、1M文脈）がエージェント系ベンチマークを大幅更新した。条件の違い（ハーネス、オフライン部分集合、引用値）を含む自社評価である。

# Open questions
- Kimi K3.1 Proの技術レポート原典と日付の確定。
- Qwen4オープンウェイトの他サイズと、Qwen4-Maxの技術開示範囲。
- DeepSeek V4技術論文の原典確認と、V4.1 Proの公式発表の有無。
- Llama 5技術レポートの公式確認（二次情報のみで未収録）。

- Meta ArtRL（2026-12-11）は報酬分散ゼロの課題をエージェントが書き換えて難易度を保つRL手法で、Terminal-Bench 2.1で固定課題RL比1.7〜2.0倍の改善幅を著者が主張する（自己評価、[ArtRL](20261211_meta-artrl.md)）。OpenAI mathの12月12日追加分は拡張リーマン予想等の主張にLean形式化を付け、外部カーネル再検証の全通過が報じられるが、定式化の忠実性は未検証である（draft、[OpenAI math](20261212_openai-math-erh-lean.md)）。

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
- [Meta ArtRL](20261211_meta-artrl.md)
- [OpenAI math 拡張リーマン予想](20261212_openai-math-erh-lean.md)
- [DeepSeek-V4.1-Flash-1214：エージェント性能を大きく更新](20261214_deepseek-v4-1-flash-1214.md)
- Google 2026-12-15のGemini Decision 2は判定専用モデルで監視・分類の専用化を安く速くする。Lyria 4は編集単位とSynthID透かしを備える。
- [Gemini Decision 2とLyria 4](20261215_google-gemini-decision-2-lyria-4.md)
- [Meta: Muse Video 2 / Muse Image 2](20261216_meta-muse-video2-image2.md)
- [Gemini Live 1 / Live Duplex 1](20261216_gemini-live-duplex-1.md): 全二重の音声・映像対話と本番音声エージェント。設計単位がターンから連続ストリームへ移る。
- [Meta Muse Realtime Voice](20261217_meta-muse-realtime-voice.md): 音声層と推論層を分け、会話中に非同期委任する方式。
- [OpenAI GPT-Live-1.2: 全二重音声をライブ映像へ拡張](20261218_gpt-live-1-2.md)
- [Google Gemini Helium: 高頻度・並列サブエージェント向け高速モデル](20261218_gemini-helium.md)
- [Meta Muse Glimmer 1.5: 30B密マルチモーダルのオープンウェイト](20261218_muse-glimmer-1-5.md)
- [DeepSeek 3FS vnext: 約100PiBのKVキャッシュ基盤](20261219_deepseek-3fs-vnext.md)
- [Google EmbeddingGemma for Biomedicine](20261217_embeddinggemma-biomedicine.md)
- [Claude Opus 5.6 / Sonnet 5.6と276ページのシステムカード](20261221_claude-opus-sonnet-5-6.md)
- [OpenAI VoyagerとGPT-Ada: 審査制のフロンティア早期アクセス](20261221_openai-voyager-gpt-ada.md)
- [Google AI & Economy ATLAS 2.0: 6,000万件の利用分析](20261221_google-atlas-2.md)
- [Moonshot AI Kimi K3.2 Flash](20261222_kimi-k3-2-flash.md): 1M文脈・画像動画入力の高速低価格モデル。APIと重みは数週間後、範囲逸脱を限界として明記。
- [Google Gemini Helium for cyber: Fairwind承認アカウントへ開放](20261223_gemini-helium-for-cyber.md)
