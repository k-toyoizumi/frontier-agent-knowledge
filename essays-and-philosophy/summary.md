---
type: Category Summary
title: "思想とエッセイまとめ"
description: "各社公式のエッセイ、憲章、思想表明を統合した見解。速度への態度、行動仕様、知能の前提、開放性をめぐる各社の思想を比較する。"
tags: [essays-and-philosophy, summary]
status: stable
stale_after: 2027-06-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:25:00+09:00 }
verified: []
x-pola-category: essays-and-philosophy
x-pola-published: 2026-12-12
---

# Overview
思想とエッセイの現在の統合見解である。各社が「何のために、どういう前提で作っているか」を語る文書を集める。技術レポートが「何ができるか」を示すのに対し、こちらは「何を目指し、何を前提に設計すべきか」を示す。個人の見解、会社の公式見解、インタビュー発言、元責任者の個人エッセイは区別して記録する（フロントマターの `x-pola-voice`）。

# Integrated view

## 速度への態度が分かれる
- Altmanは滑らかな加速（Gentle Singularity、2025）を描き、Amodeiは2026年に速度調整（Pacing）を提唱した。Hassabisは突破待ちの漸進論（jagged intelligence、2030年頃のAGI）を取る。
- エージェント開発の前提速度が各社で異なるため、「速く出す」こと自体のリスク評価が設計変数になる。

## 行動仕様の公開競争
- Anthropicの憲法（2026）とOpenAIのModel Spec（2024〜）は、いずれもCC0で公開された「モデル向け行動文書」である。規則列挙から理由説明への移行と、指示階層の明文化が共通する。
- 原則文書は書き換わる。OpenAI憲章（2018）の競合支援約束は2026年の原則で後退し、Googleの明示的禁止リストは裁量判断へ移行した。改訂履歴自体が統治の透明性の対象になる。

## 知能の前提をめぐる対立
- Moonshot: 無損失の長文脈が知能の前提であり、個人化は文脈の蓄積で実現する。スケーリングは多次元（効率・文脈・エージェント群）。
- LeCun: トークン生成の拡大では届かず、世界モデルで行動を事前検証する転換が必要（Meta公式ではなく個人プログラム）。
- DeepSeek: 推論は教えるのではなくインセンティブで引き出す。独創への賭けと抑制が成功条件。
- Qwen（林俊旸）: 「長く考える」から「行動するために考える」へ。訓練対象はモデル→エージェント→システムへ移り、環境設計とハーネス工学が競争力を決める。

## 開放性の思想と現実
- Zuckerberg（2024）はLinux類推で開放を主張したが、Metaの旗艦は閉鎖型へ移行した。DeepSeekは本番インフラとコスト構造の開示まで進み、MoonshotとQwenはオープンウェイトを「知能の民主化」と位置づける。
- 開放性の主張は供給条件として検証すべきであり、移行可能性の設計が前提になる。

## 定義と測定の政治学
- DeepMindの段階論、OpenAI憲章の経済的定義、Amodeiの「powerful AI」定義は、それぞれ統治の発動条件を左右する。
- METRは能力を人間の時間で測る測定哲学を、UK AISIは「評価は認証ではなく情報と調整の基盤」という規範を示す。

# Cross-company comparison
| 観点 | Anthropic | OpenAI | Google | Meta | DeepSeek | Moonshot | Qwen |
|---|---|---|---|---|---|---|---|
| 速度 | 調整（Pacing） | 滑らかな加速 | 突破待ちの漸進 | 自己改善の兆し | 抑制が条件 | 効率で加速 | 検証で加速 |
| 行動仕様 | 憲法（理由説明） | Model Spec（指揮系統） | 原則＋裁量 | 個人の代理人 | ポリシー格付け | モデル自体がエージェント | 思考予算 |
| 知能の前提 | 解釈可能性 | 資源とコスト曲線 | 段階論・安全論証 | 世界モデル（個人） | インセンティブ | 長文脈 | 環境と検証 |

# Reading guidance
- 指導者の個人エッセイは会社の方向性と連動するが、公式見解ではない。引用時は立場を明記する。
- インタビュー発言は一次だが、媒体の編集を経ている。元責任者の個人エッセイ（林俊旸、LeCun）は当事者の一次証言として価値が高いが、会社の現行方針とは区別する。
- 思想文書の主張は、技術レポートと外部評価で検証してから設計判断に使う。

- 2026-12-13、Amodeiが60 Minutesで「育てるもので中身は分からない」「速度は人間が追える範囲へ」と語った（インタビュー、draft）。Model 7リスク更新と併せて速度への態度の材料になる。

- 2026-12-18、DeepMind解釈可能性責任者Neel Nandaが辞任しMETRへ。CoT監視の期限（6〜12か月は個人の見積もり）と開発減速を主張する元責任者の個人見解（[Nanda辞任](20261218_neel-nanda-resignation-metr.md)）。

# Open questions
- Hassabisの単独公式エッセイの有無（現状はインタビューと研究エッセイに分散）。
- Personal Superintelligence一次ページの直接確認と、Zuckerberg 2026年続編エッセイの一次確認。
- 杨植麟GTC 2026講演の公式セッションページと、DeepSeek「克制」発言の公式確認。

# Documents
- [Machines of Loving Grace](20241001_machines-of-loving-grace.md)
- [The Urgency of Interpretability](20250401_urgency-of-interpretability.md)
- [The Adolescence of Technology](20260101_adolescence-of-technology.md)
- [We Must Pace the Frontier](20260901_we-must-pace-the-frontier.md)
- [Claudeの憲法](20260122_claudes-new-constitution.md)
- [モデル福祉の探求](20250424_exploring-model-welfare.md)
- [Claudeの性格](20240608_claudes-character.md)
- [Our principles](20260401_openai-our-principles.md)
- [Model Spec](20240508_openai-model-spec.md)
- [OpenAI Charter](20180401_openai-charter.md)
- [Reflections](20250105_altman-reflections.md)
- [Three Observations](20250209_three-observations.md)
- [The Gentle Singularity](20250610_gentle-singularity.md)
- [Levels of AGI](20231101_levels-of-agi.md)
- [A new golden age of discovery](20241101_golden-age-of-discovery.md)
- [Google AI Principlesの改訂](20250204_google-ai-principles-revision.md)
- [An Approach to Technical AGI Safety](20250401_technical-agi-safety-approach.md)
- [Open Source AI Is the Path Forward](20240723_open-source-ai-path-forward.md)
- [Personal Superintelligence](20250730_personal-superintelligence.md)
- [World models](20260101_lecun-world-models.md)
- [A Path Towards Autonomous Machine Intelligence](20220627_path-towards-autonomous-machine-intelligence.md)
- [梁文锋インタビュー](20240701_deepseek-liang-interview-36kr.md)
- [DeepSeek Open Source Week](20250224_deepseek-open-source-week.md)
- [DeepSeek-R1の思想](20250901_deepseek-r1-nature.md)
- [克制の発言記録](20260722_deepseek-restraint-doctrine.md)
- [杨植麟インタビュー](20240221_moonshot-yang-interview.md)
- [Kimi K2の枠組み](20250728_kimi-k2-agentic-intelligence.md)
- [Kimi K2 Thinking](20251106_kimi-k2-thinking.md)
- [GTC 2026講演](20260301_yang-gtc-2026-scaling.md)
- [张予彤講演](20251130_zhang-yutong-talk.md)
- [Qwen3: Think Deeper, Act Faster](20250428_qwen3-think-deeper-act-faster.md)
- [Qwen3-Coder-Next](20260203_qwen3-coder-next.md)
- [Agentic Thinking](20260326_lin-agentic-thinking.md)
- [METR時間地平線](20250319_metr-time-horizons-philosophy.md)
- [UK AISI評価へのアプローチ](20240201_aisi-evaluation-approach.md)
- [再帰的自己改善WP](20261210_anthropic-rsi-working-paper.md)
- [Amodei「60 Minutes」インタビュー：作り方は分かっても中身は分からない](20261213_amodei-60-minutes.md)
- OpenAI 2026-12-14の公式エッセイは完全な再帰的自己改善を追求しないと明言し、理解可能性への投資と人間の説明責任を約束した。閾値と外部検証は未提示。
- [OpenAI人間の理解の保持](20261214_openai-preserving-human-understanding.md)
- [OpenAI: 人間の制御の速度で進む（Advancing at the Pace of Human Control）](20261215_openai-advancing-pace-human-control.md)
- [OpenAI Public Benefit Impact Report 2026](20261217_openai-pbc-impact-report-2026.md)
- [Claude憲章v2: マルチエージェント規範と無許可内部告発の禁止](20261221_claude-constitution-v2.md)
- [Altman: 連邦機関によるフロンティアAI規制の提案（2026-12-23）](20261223_altman-federal-agency-proposal.md)
