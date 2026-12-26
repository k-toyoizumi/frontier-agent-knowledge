---
type: Category Summary
title: "エージェント工学まとめ"
description: "長期タスク、マルチエージェント統治、ハーネス設計、コストと品質など、エージェントを実務で動かすための設計知識。"
tags: [agent-engineering, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:55:00+09:00 }
verified: []
x-pola-category: agent-engineering
x-pola-published: 2026-12-12
---

# Overview
エージェント工学の現在の統合見解である。モデルの賢さに加え、統治、ハーネス、評価、コスト設計が実務性能を決める。ハーネスは能力だけでなく安全性も変える。

# Integrated view
- マルチエージェントでは、共有資源、重複、ルール増殖といった集合的失敗が起き、明文の制度設計が結果を大きく変える。自己統治実験では独立した専任陪審が乗っ取りを防ぎ、「誰が裁くか」が要になった。
- 長時間の研究・開発タスクでは、最良のエージェントでも専門家基準への到達は低く、失敗案の再実行が支配的である。戦略リセットの強制が有効である。
- ハーネス依存性は能力と安全性の両方に現れる。同一モデル・同一ベンチマークで3倍差、安全性行動率で最大46ポイント差が実測された。
- 判定専用モデル（Gemini Decision 1）のように、分類・判定を生成から切り離す部品化が進んでいる。
- 推論努力とモデル選択は、単価ではなくタスク完了までの総コストと成功率で評価する。
- DeepSeek Harness 0.3.0系（2026-12-11〜12、原典未確認draft）は、MCPコネクタのマーケットプレイスと他社ハーネスからのMCP移行を打ち出し、設定の移植性が競争軸になっている（[DeepSeek Harness 0.3.0系](20261212_deepseek-harness-0-3-0.md)）。

# Cross-company comparison
| 観点 | Anthropic | Google | Meta | 中国勢 |
|---|---|---|---|---|
| 貢献 | マルチエージェント統治の実験 | 自己統治実験、判定専用モデル | 実務タスクのベンチマーク | ハーネス垂直統合、Towerモード |
| 実務含意 | 書面ルールと台帳 | 独立陪審、部品化 | 戦略リセット | プラグイン化、順序制御 |

- 2026-12-14、Google Geminiエージェントが継続スレッド＋先回り通知＋重要操作の承認＋隔離VMという個人エージェントの標準形を示した。MetaはLean機械検証によるコード証明（code-proofスキル）を公開した（draft）。

- 2026-12-17〜18、検証可能な領域でのエージェント実績が並んだ: Anthropic Rattle（x86バイト列まで証明、研究プレビュー）、Google Cogentic（数学8件、Lean/専門家検証）、OpenAI×Etched（未見チップのカーネル最適化）。共通項は決定的な測定・検証器と反復の組み合わせである（[Rattle](20261217_anthropic-rattle.md)、[Cogentic](20261218_google-cogentic-math-proofs.md)、[Etched](20261218_openai-etched-kernels.md)）。

# Open questions
- マルチエージェント統治の制度が、組織境界を越えた場合にどう働くか。
- 長期タスクの品質基準を、ハーネス間で比較可能にする方法。
- 判定専用モデルの選択肢設計を、誰がどう保守するか。

- Anthropic async tools（2026-12-09 GA、2026-12-17原典確認済み）は遅いツールを running 結果で先行返却し結果を後続ターンで届ける。ジョブ台帳・期限・承認の執行はアプリ側の責務になり、遅延結果は信頼境界を越える入力として照合が必要（[async tools](20261209_anthropic-async-tools.md)）。

# Documents
- [マルチエージェント統治](20261209_anthropic-multi-agent-governance.md)
- [Mini-Frontier-Lab](20261206_meta-mini-frontier-lab.md)
- [推論努力と総コスト](20261204_qwen-reasoning-effort-cost.md)
- [Gemini Decision 1](20261111_gemini-decision-1.md)
- [AI Agents Can Self-Govern](20261204_ai-agents-self-govern.md)
- [DeepSeek Harness](20261017_deepseek-harness.md)
- [Kimi Code Towerモード](20261210_kimi-code-tower-mode.md)
- [Anthropic async tools](20261209_anthropic-async-tools.md)
- [Google Geminiエージェント：継続会話と先回り支援](20261214_gemini-agent.md)
- [Meta Code Proof For Everybody：Leanでコード証明を機械検証](20261214_meta-code-proof.md)
- Anthropic 2026-12-15の実証では、エージェントチーム拡大は主に到達時間を買い（scaling factor約0.5の例）、品質上限は小チームも時間をかければ追いつく。調整コストと手続き増殖の監視が要る。
- [Anthropicチーム拡大の実証](20261215_anthropic-scaling-agents.md)
- OpenAI Skydive（2026-12-14、公式確認済み）は高速画面操作に内部活性プローブ＋推論レビューの同期2段監視を採用した。プローブの取りこぼしが上限を決める。
- [OpenAI Skydive](20261214_openai-skydive.md)
- Google 2026-12-15の科学事例は形式証明・実験・PRマージなど外部検証可能な成果とセットで提示された。
- [Google Gemini 4科学事例](20261215_google-gemini-4-science.md)
- [Anthropic Claude Codeベストプラクティス再考](20261217_anthropic-claude-code-best-practices.md): ベストプラクティスの中心はプロンプトから環境設計へ移り、指示・承認・確認・起動をモデル／ハーネス／環境へ委ねる。硬い規則は決定論的チェックへ、検証は機械判定へ、生成とレビューは分離する。
- [Anthropic Claude Conjectures](20261217_anthropic-claude-conjectures.md): 数千エージェントの候補生成＋批判・再現・採点の分離＋検証への資金付け。生成が安くなると律速は検証になる。
- [Qwen Code v0.30.5/v0.30.6: 自発的PlanモードとPostToolUse出力差し替え](20261217_qwen-code-0-30-5.md)
- [Meta Muse Network: 個人エージェント同士の協調と共有スペース](20261221_meta-muse-network.md)
- [Anthropic: AIがAI研究をどう変えているか（draft）](20261221_anthropic-how-ai-changing-research.md): AL4以上約51%、決定業務は14%にとどまる自己測定。
- [Anthropic Structured Outputs v2: スキーマ一致保証の終了](20261221_anthropic-structured-outputs-v2.md)
- [OpenAI Codex CLI 0.180.0: 自動承認レビューが既定化](20261223_openai-codex-cli-0-180-auto-review.md)

- 2026-12-21〜23、API契約と承認既定値の変更が続いた: Structured Outputs v2でスキーマ一致保証が終了し自前検証が必須化、Codex CLI 0.180.0で条件付き自動承認レビューが既定化。モデル・ツール更新は安全姿勢の変更として扱う（[Structured Outputs v2](20261221_anthropic-structured-outputs-v2.md)、[Codex 0.180.0](20261223_openai-codex-cli-0-180-auto-review.md)）。
- [OpenAI: 研究加速レポート中間更新（2026-12-23）](20261223_openai-research-acceleration-update.md)
- [OpenAI事前構築エージェント3種](20261223_openai-prebuilt-agents.md): 用途別に読み取り専用権限を分離したテンプレート群。精度数値は未公表。
