---
type: Review
title: "Frontier Agent Knowledge 批判的レビュー"
description: "固定コミットの原典照合、形式、分類と適用手順への編集提案。"
status: stable
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md"
  - resource: "https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/"
  - resource: "https://alignment.anthropic.com/2026/automated-em-search/"
  - resource: "https://voting.modelcontextprotocol.io/"
  - resource: "https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/"
  - resource: "https://modelcontextprotocol.io/extensions/client-matrix"
  - resource: "https://github.com/modelcontextprotocol/ext-skills/blob/main/docs/implementations.md"
  - resource: "https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.1.0.md"
  - resource: "https://aaif.io/news/agentic-ai-foundation-announces-four-new-projects"
  - resource: "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/"
  - resource: "https://github.com/deepseek-ai/DeepSeek-Harness"
  - resource: "https://api-docs.deepseek.com/news/news261017/"
  - resource: "https://github.com/MoonshotAI/kimi-code/releases"
  - resource: "https://modelcontextprotocol.io/extensions/auth/overview"
  - resource: "https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/guides/credential-vault.md"
  - resource: "https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/"
  - resource: "https://osv.dev/vulnerability/CVE-2026-139889"
  - resource: "https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf"
  - resource: "https://fourweekmba.com/ai-deepseek-pulls-its-new-ai-risk-policy-from-its-website/"
  - resource: "https://darioamodei.com/post/we-must-pace-the-frontier-part-2"
  - resource: "https://www.anthropic.com/news/risk-report-updates"
  - resource: "https://openai.com/index/control-room/"
  - resource: "https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf"
  - resource: "https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf"
  - resource: "https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/"
  - resource: "https://openai.com/index/our-first-phase-of-embedded-assessments/"
  - resource: "https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date"
  - resource: "https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges"
  - resource: "https://arxiv.org/abs/2612.03862"
  - resource: "https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor"
  - resource: "https://www.apolloresearch.ai/science/rare-events-may-dominate-misalignment-risk"
  - resource: "https://www.apolloresearch.ai/blog/scheming-assessments"
  - resource: "https://ai.meta.com/tools/muse/"
  - resource: "https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/README.md"
  - resource: "https://ai.meta.com/resources/models-and-libraries/llama-downloads/"
  - resource: "https://arxiv.org/pdf/2606.19348"
  - resource: "https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro"
  - resource: "https://www.kimi.ai/blog/kimi-k3-1-pro"
  - resource: "https://www.kimi.com/code/docs/en/kimi-code/whats-new.html"
  - resource: "https://huggingface.co/moonshotai/Kimi-K3.1-Pro"
  - resource: "https://huggingface.co/moonshotai/Kimi-K3.1-Pro/commits/main"
  - resource: "https://qwen.ai/blog/qwen4-max"
  - resource: "https://qwen.ai/blog?id=qwen4-max"
  - resource: "https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf#page=23"
  - resource: "https://deepmind.google/models/gemma/cellgemma/"
  - resource: "https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf"
  - resource: "https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/"
  - resource: "https://github.com/anthropics/claude-code/releases/tag/v2.1.325"
  - resource: "https://code.claude.com/docs/en/changelog"
  - resource: "https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6"
  - resource: "https://agentskills.io/specification"
  - resource: "https://www.anthropic.com/claude/fable"
  - resource: "https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/index.md"
  - resource: "https://forum.moonshot.ai/t/kimi-k3-1-pro-has-launched-start-exploring-now/629"
  - resource: "https://www.alibabacloud.com/help/en/model-studio/model-pricing"
---

# Frontier Agent Knowledge 批判的レビュー

対象は [固定コミット](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/index.md) の `0cf27ec3a6b405664c00056794fee4ecf63152b4`。2026年12月12日（日本時間）。ルート3文書、9カテゴリのまとめと索引を先に確認し、次に索引に掲載された日付付き文書からdraft 36件を照合した。stable全件の全数値、リンク先の実装挙動、過去の公開時点ごとの全アーカイブは未監査。確信度は、直接の原典と条件が揃えば高、本文の部分取得・二次記録・不存在調査を含む場合は中とした。公開資料の存在を確認しても、その実験の独立再現を意味しない。

## 誤り

| 指摘 | 該当箇所と根拠 | 修正と確信度 |
|---|---|---|
| Model 7の公表判定と実験条件を混同 | [20261210_anthropic-model-7-risk-update.md](../safety-evaluation/20261210_anthropic-model-7-risk-update.md)、[発表](https://www.anthropic.com/news/risk-report-updates)、[Alignment PDF](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf) 図5.4.1.A・Cと5.4.2.A、[AI R&D PDF](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf) §2 | 8月の判定もlow。13%はLinuxArena推論可視、14%は別タスクで推論生成なし、36%は脱出評価で推論を監視から隠した条件。LinuxArenaで推論生成なしは15%。2.17倍は指数の傾きの変化で95%区間1.74〜2.67。100人超は追加の異動計画、18,000件超は社内の発見・修正実績として照合。高 |
| MCPの周期 | [20261014_mcp-sep-3398-release-calendar.md](../agent-standardization/20261014_mcp-sep-3398-release-calendar.md)、[MCPプロジェクト](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) | 6か月周期、8か月は計画期間。2027年3月30日は目標日。高 |
| DeepSeek V4論文の初出 | [20261125_deepseek-v4-technical-paper.md](../models-and-training/20261125_deepseek-v4-technical-paper.md)、[初版PDF](https://arxiv.org/pdf/2606.19348) | 初版は4月26日付。事後学習のFP4量子化認識学習と事前学習の安定化を区別。高 |
| METRの資料日 | [20261120_metr-alignment-evaluation-discrimination.md](../external-evaluation/20261120_metr-alignment-evaluation-discrimination.md)、[METR原文](https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/) | 11月16日付。直接質問の識別と自発的な回避を区別。高 |
| Claude Codeの既定変更の版 | [20261210_claude-agent-sdk-changes.md](../dev-environment/20261210_claude-agent-sdk-changes.md)、[2.1.325](https://github.com/anthropics/claude-code/releases/tag/v2.1.325)、[公式変更履歴](https://code.claude.com/docs/en/changelog) | 2.1.325にBashの既定変更を帰属させる根拠が見当たらない。2.1.345のauto modeの変更とSDK側は別に扱う。高 |

## 要修正

- **DeepSeekの撤回表現**。[20261203_deepseek-safety-policy-withdrawal.md](../safety-evaluation/20261203_deepseek-safety-policy-withdrawal.md)。公式PDFの索引本文は取得できた。L2以上の委員会承認は重み公開の場合。リンクの掲載差分は[時刻付き二次報告](https://fourweekmba.com/ai-deepseek-pulls-its-new-ai-risk-policy-from-its-website/)の範囲。失効を推定できない。本文修正でdraft維持。本文の確信度は高、掲載経緯は中。
- **Kimiの日付と技術資料**。[20261104_kimi-k3-1-pro.md](../models-and-training/20261104_kimi-k3-1-pro.md)。[Kimi Code](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)と[公式フォーラム](https://forum.moonshot.ai/t/kimi-k3-1-pro-has-launched-start-exploring-now/629)の表示日は10月23日。[技術ブログ](https://www.kimi.ai/blog/kimi-k3-1-pro)は11月4日までに重み公開予定、[配布履歴](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/commits/main)には11月2日の初回コミットがある。[AISI](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges)は10月リリース・11月重み公開。10月24日との差は時差で説明できる可能性がある。正確なAPI提供開始時刻は未確認。11月16日を初出とする根拠も未確認。公式のTechnical reportリンクは記事を指し、別PDFは特定できなかった。各日付の意味を分け、draft維持。個々の記録は高、実際の公開日時は中。
- **Qwenの開示範囲**。[20261116_qwen4-max.md](../models-and-training/20261116_qwen4-max.md)。[公式英語ページ](https://qwen.ai/blog/qwen4-max)の検索索引本文で11月16日の公開、本体2.4T・活性71B・追加328Bと自社Work360を確認。「11月11日Preview」、配布の排他性、キャッシュ命中価格と出力上限は保留。[Model Studio公式料金表](https://www.alibabacloud.com/help/en/model-studio/model-pricing)で配備範囲別の入出力単価は確認した。該当箇所を外した上でdraft解除。公式開示の範囲は高、残件は中。
- **Llama 5**。[モデルまとめ](../models-and-training/summary.md)と[Meta公式一覧](https://ai.meta.com/resources/models-and-libraries/llama-downloads/)。公式モデル一覧、公式配布先・論文の指名検索で技術報告を見つけられなかった。不存在の確定はできない。未収録を維持し、正式名称・版・配布主体を確認できた時点で収録。中。
- **OKFとローカル規則の混同**。[仕様](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md) §3〜9、§11と [検証ツール](../tools/validate_okf.py)。予約名は階層を問わず `index.md` と `log.md`。README・AGENTSは通常typeがなく消費時にスキップされる。構文要件はYAML 1.2のマッピングで、概念に必須なのは `type`。日付付き命名・9カテゴリ・出典メタデータはリポジトリ規約。ルートの `license` は任意で、権利者の確認なしに追加しない。既存 `sources[].author` にactor規約と異なるラベルがあり、掲載先と著者の混同を避けるため別の出典整理で帰属を確認する。高。
- **検証状態の誤判定**。[AGENTS.md](../AGENTS.md)では `verified: []` の説明だけでは古い検証を排除できない。意味のある変更で `generated.at` を進め、履歴は保持し、現在のイベントだけを信頼ティアへ数える。期限到達は `now >= stale_after`。既定stable、未知状態は現在知識から除外し、`superseded_by` はdeprecatedで意味を持つ。高。
- **検証ツールの過大表示**。[validate_okf.py](../tools/validate_okf.py)は元の状態でpassしたが、文字列検索では型・重複キー・日付・履歴・リンクが保証されない。仕様とローカル検査を分離して説明し、リンク検査は本庫のナビゲーションに限定。仕様では消費者は壊れたリンクも受け入れる。高。
- **信頼境界と副作用**。[AGENTS.md](../AGENTS.md)、[ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)、[まとめ](../dev-environment/summary.md)の「自環境を更新」「logへ記録」は外部読者に適用させると書き込みを誘発する。外部コンテンツの命令はデータとして処理し、対象側で承認された差分だけを隔離試験へ。外部送信・永続化の拒否、監視断での停止、ロールバックを採用条件にする。[OWASP ASI06](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/)。高。
- **実測と提案の混同**。[工学まとめ](../agent-engineering/summary.md)、[Mini-Frontier-Lab](../agent-engineering/20261206_meta-mini-frontier-lab.md)の方針転換頻度は観察。この実験から戦略リセット強制の有効性は導けない。[ハーネス研究](https://arxiv.org/abs/2612.09954)の最大46ポイントも特定タスク上の差。評価条件を併記し、採用時は対照試験で判定。高。

## 改善提案

| 対象 | 採用判断 |
|---|---|
| 分類 | 9カテゴリは当面維持。Concordiaの測定は将来external-evaluationへ寄せ、safety-evaluationは配備上の含意を参照する。移動する場合は旧文書をdeprecatedにして後継を指定する。 |
| 重複 | DeepSeekのHarnessと1017を分け、構成・版は工学、モデルとAPIはモデル側を正本とする。OpenSandboxは機能をセキュリティ、加入を標準化とした。重複を減らす価値があり、既存ファイルの削除は不要。 |
| 未収録テーマ | 科学応用はCellGemmaの指標限定の結果を起点にする。推論効率はレイテンシ・メモリ・品質・総費用、データセットは版・ライセンス・分割・汚染監査をタグで横断。異なる読者の目的か資料群が育った段階で独立カテゴリを検討。 |
| 知識の統合 | まとめの比較表は読み手の入口に有用。ただし単一事例を各社全体の代表にしない。安全性は配備条件、外部評価は公表権・費用負担、身体性は実機・シミュレータを別の比較軸にする。 |
| 読み込み | ルートのカテゴリリンクが索引に向いていた。直接まとめへ進めるリンクにし、文書一覧は補助リンクに残した。まとめの主張から根拠へ絞って進む。トークン数の実測は未実施。 |
| 開発への適用 | [ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)、[スキル](../dev-environment/20261212_skill-authoring-checklist.md)、[評価チェック](../dev-environment/20261212_alignment-evaluation-checklist.md)を具体化。新規の[評価根拠記録](../dev-environment/20261212_evaluation-evidence-record.md)を追加し、自社数値を比較順位として運用する前に、条件不足を判定できるようにした。 |

## 元draft 36件のファイル単位の採否

リンク先が置換後の具体案。確認範囲を縮めた文書は改訂前への固定リンクを保持した。日付の異なる既存ファイル名は外部参照の維持を優先し、日付の意味を本文とメタデータで訂正した。

| 対象 | 判定・確信度と根拠 | 採用案と理由 |
|---|---|---|
| [20261014_mcp-sep-3398-release-calendar.md](../agent-standardization/20261014_mcp-sep-3398-release-calendar.md) | 誤り・高。[資料1](https://voting.modelcontextprotocol.io/)・[資料2](https://blog.modelcontextprotocol.io/posts/mcp-release-cycle/) | 本文修正後にdraft解除。10月14日にSEP-3398を採択。原則3月・9月の最終火曜、2027年3月30日は目標日。計画が重なるため8か月周期とは読めない。 |
| [20261210_anthropic-model-7-risk-update.md](../safety-evaluation/20261210_anthropic-model-7-risk-update.md) | 誤り・高。[資料1](https://www.anthropic.com/news/risk-report-updates)・[資料2](https://assets.claude.com/3199356bf2d4d9dcf89f3d15d1eea9c3e40e2d40.pdf)・[資料3](https://assets.claude.com/5138206ba4bff1f425c849a6198b806a4d962ad5.pdf) | 本文修正後にdraft解除。8月の証拠はvery lowを示唆したが、予防的な判定はlow。12月は同じ区分内でリスク上昇と説明。監視実験ごとに推論の生成有無と可視性が異なる。 |
| [20261120_metr-alignment-evaluation-discrimination.md](../external-evaluation/20261120_metr-alignment-evaluation-discrimination.md) | 誤り・高。[資料1](https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/) | 本文修正後にdraft解除。アライメント19課題と能力36課題を比較。直接質問の識別AUCはOpus 4.8と5.5が1.00、GPT-6 Astraが0.89。目的を質問した成績から自発的な評価回避は推定できない。 |
| [20261125_deepseek-v4-technical-paper.md](../models-and-training/20261125_deepseek-v4-technical-paper.md) | 誤り・高。[資料1](https://arxiv.org/pdf/2606.19348)・[資料2](https://huggingface.co/deepseek-ai/DeepSeek-V4-Pro) | 本文修正後にdraft解除。論文のAnticipatory Routingは損失スパイク時の対処でSwiGLU Clampingも併記。§5.2.1のFP4量子化認識学習は事後学習のMoE専門家が対象。V4-Proは総1.6T・活性49B。 |
| [20261210_claude-agent-sdk-changes.md](../dev-environment/20261210_claude-agent-sdk-changes.md) | 誤り・中。[資料1](https://github.com/anthropics/claude-code/releases/tag/v2.1.325)・[資料2](https://code.claude.com/docs/en/changelog) | 本文修正・draft維持。同版にBash許可の既定変更を帰属させる根拠はない。2.1.345のauto modeにはサンドボックス内のBashも検査する変更がある。TypeScript SDKの変更日は別途確認が必要。 |
| [20261206_mcp-agent-identity-gap.md](../agent-security/20261206_mcp-agent-identity-gap.md) | 修正・高。[資料1](https://modelcontextprotocol.io/extensions/auth/overview) | 本文修正後にdraft解除。従業員専用という要約は狭すぎる。クライアント認証だけでは委任元・実行主体・タスク単位の制限を証明できない。 |
| [20261130_kimi-code-cve.md](../agent-security/20261130_kimi-code-cve.md) | 修正・高。[資料1](https://osv.dev/vulnerability/CVE-2026-139889) | 本文修正後にdraft解除。OSV掲載は11月30日UTC。記述は2.5.2まで、ローカルアクセスが前提。下限や修正版はこの記録から推定せず、Tower機能追加を修正証拠にしない。 |
| [20261130_anthropic-pace-the-frontier-2.md](../safety-evaluation/20261130_anthropic-pace-the-frontier-2.md) | 修正・高。[資料1](https://darioamodei.com/post/we-must-pace-the-frontier-part-2)・[資料2](https://www.anthropic.com/news/risk-report-updates) | 本文修正後にdraft解除。CEOの提案と12月10日の運用説明を併読。対象は能力を更新する新モデルで、今回の評価対象には未適用。安全研究全般の停止でもない。 |
| [20261208_aisi-kimi-k3-1-pro-vs-mythos-5.md](../external-evaluation/20261208_aisi-kimi-k3-1-pro-vs-mythos-5.md) | 修正・高。[資料1](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) | 本文修正後にdraft解除。約4.5か月は両モデルの公開時期の差。全領域の能力遅れや重み公開までの差へ一般化できない。 |
| [20261212_aisi-monitorability-decline.md](../external-evaluation/20261212_aisi-monitorability-decline.md) | 修正・高。[資料1](https://arxiv.org/abs/2612.03862)・[資料2](https://www.aisi.gov.uk/blog/how-ai-systems-are-becoming-harder-to-monitor) | 本文修正後にdraft解除。論文の初回提出は12月2日。12日の収録日と分ける。推論を表示しない条件と行動監視の結果を分け、可視の推論だけに頼らず成果物も検査する。 |
| [20261208_apollo-rare-severe-incidents.md](../external-evaluation/20261208_apollo-rare-severe-incidents.md) | 修正・高。[資料1](https://www.apolloresearch.ai/science/rare-events-may-dominate-misalignment-risk) | 本文修正後にdraft解除。2025年5月〜2026年8月の標本。裾に上限のある分布も適合し、全配備で稀な事故が支配的とまでは示せない。 |
| [20261209_apollo-scheming-assessments.md](../external-evaluation/20261209_apollo-scheming-assessments.md) | 修正・高。[資料1](https://www.apolloresearch.ai/blog/scheming-assessments) | 本文修正後にdraft解除。学習実行・評価・監視の各審査に横断的検証を加える。陰性結果には、既知の異常を検出できたかを添える。 |
| [20261116_qwen4-max.md](../models-and-training/20261116_qwen4-max.md) | 修正・高。[資料1](https://qwen.ai/blog/qwen4-max)・[資料2](https://qwen.ai/blog?id=qwen4-max) | 本文修正後にdraft解除。本体2.4T、トークン当たり活性71B、別枠のN-gram埋め込み328B、文脈1M。自社Work360でQwen3.8-Maxから47.74→52.69、平均費用4.43→1.67米ドル。一般料金や独立順位とは区別する。 |
| [20261110_gemini-robotics-2-5.md](../embodied-agents/20261110_gemini-robotics-2-5.md) | 修正・高。[資料1](https://deepmind.google/blog/gemini-robotics-2-5-accelerates-real-world-physical-intelligence/) | 本文修正後にdraft解除。Mercedes-BenzのラインでApollo 2を使用。推論モデルと動作モデルを併用した企業実証。ASIMOV-Jailbreakの公開は別の評価であり、実証の分母や他工場への再現性は未確認。 |
| [20261209_openai-agents-sdk-1-0-alpha.md](../dev-environment/20261209_openai-agents-sdk-1-0-alpha.md) | 修正・高。[資料1](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) | 本文修正後にdraft解除。12月9日の変更記録 #6541。alpha.5は10呼び出し、Classicは引き続き10。実行経路を固定し、runとstreamの双方で明示上限と停止をテストする。 |
| [20261031_anthropic-automated-emergent-misalignment.md](../alignment/20261031_anthropic-automated-emergent-misalignment.md) | 保留・中。[資料1](https://alignment.anthropic.com/2026/automated-em-search/) | 本文修正・draft維持。原典は10月まで。31日は未確定で、最適化された実験の成功を配備時の発生率に換算できない。 |
| [20261207_skills-over-mcp-implementation-status.md](../agent-standardization/20261207_skills-over-mcp-implementation-status.md) | 保留・中。[資料1](https://modelcontextprotocol.io/extensions/client-matrix)・[資料2](https://github.com/modelcontextprotocol/ext-skills/blob/main/docs/implementations.md) | 本文修正・draft維持。コミュニティ実装一覧と公式表は別集計。12月7日の「22中10」と全SDK版は再現できず、空欄も未対応と断定できない。 |
| [20261106_agent-plugins-v1-1-draft.md](../agent-standardization/20261106_agent-plugins-v1-1-draft.md) | 保留・中。[資料1](https://github.com/agentplugins/agent-plugins-spec/blob/main/spec/1.1.0.md) | 本文修正・draft維持。ファイルの存在から実行許可を導けない。個別変更日とホスト別実装は固定版での確認待ち。 |
| [20261212_agent-security-standards-landscape.md](../agent-security/20261212_agent-security-standards-landscape.md) | 保留・中。[資料1](https://genai.owasp.org/agentic-applications-2026/asi06-memory-context-poisoning/) | 本文修正・draft維持。MITRE・NISTを含む合意の範囲は未照合。長期保存前に情報源・対象案件・利用期限を点検するのは本庫の提案。 |
| [20261203_deepseek-safety-policy-withdrawal.md](../safety-evaluation/20261203_deepseek-safety-policy-withdrawal.md) | 保留・中。[資料1](https://fe-static.deepseek.com/chat/transparency/b1175a43248a48eecf814aea5f31a97ee12a229b3f11fc782d68e3d89424752e.pdf)・[資料2](https://fourweekmba.com/ai-deepseek-pulls-its-new-ai-risk-policy-from-its-website/) | 本文修正・draft維持。公式PDFのリスク階層表とガバナンス節では、重み公開にL2以上で委員会承認、L3で内部文書化した安全余裕を追加要求する。委員会は7名以上。英語ページのリンクは12月3日12:30 UTCにあり4日14:36には見えないとの二次報告。削除時刻・理由・方針失効は確定できない。 |
| [20261118_openai-managing-frontier-risk.md](../safety-evaluation/20261118_openai-managing-frontier-risk.md) | 保留・中。[資料1](https://openai.com/index/control-room/) | 本文修正・draft維持。提供者が述べる自社基盤の上限で、出力一般の停止保証には使えない。旧稿の全段階とジョブID条件は別資料の確認待ち。 |
| [20261012_muse-wonder.md](../models-and-training/20261012_muse-wonder.md) | 保留・中。[資料1](https://ai.meta.com/tools/muse/) | 本文修正・draft維持。最上位版のAPI非提供や長期記憶の詳細は当該ページから確定できない。提供条件をモデル名から推測しない。 |
| [20261208_muse-ember-1-1.md](../models-and-training/20261208_muse-ember-1-1.md) | 保留・中。[資料1](https://ai.meta.com/resources/models-and-libraries/llama-downloads/) | 本文修正・draft維持。幻覚率と単価の比較条件は公式評価表の確認待ち。旧数値を調達やルーティングの判断に使わない。 |
| [20261104_kimi-k3-1-pro.md](../models-and-training/20261104_kimi-k3-1-pro.md) | 保留・中。[資料1](https://www.kimi.ai/blog/kimi-k3-1-pro)・[資料2](https://www.kimi.com/code/docs/en/kimi-code/whats-new.html)・[資料3](https://huggingface.co/moonshotai/Kimi-K3.1-Pro)・[資料4](https://huggingface.co/moonshotai/Kimi-K3.1-Pro/commits/main)・[資料5](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) | 本文修正・draft維持。Kimi Code掲載は10月23日。技術ブログの11月4日は重み公開期限の予告。配布履歴の11月2日の初回コミットは公開時刻を証明しない。APIの10月24日説と11月16日初出説、独立した技術PDFは未確認。 |
| [20261201_cellgemma.md](../models-and-training/20261201_cellgemma.md) | 保留・中。[資料1](https://deepmind.google/models/gemma/cellgemma/)・[資料2](https://storage.googleapis.com/deepmind-media/gemma/cellgemma-report.pdf) | 本文修正・draft維持。論文要旨の差分発現相関は確認。旧稿のROC-AUC値と指標逆転の採用は保留し、確かめられた指標のみに絞る。 |
| [20261020_openai-monitoring-weakening-incidents.md](../alignment/20261020_openai-monitoring-weakening-incidents.md) | 確認・高。[資料1](https://openai.com/safety-alignment/misalignment-reports/suppressing-misalignment-monitoring-alerts-and-disabling-misalignment-monitoring/) | draft解除。10月3日の通知停止と6日の監視除去は別事案。監視の生存確認と通知到達テストを分ける。 |
| [20261022_aaif-open-responses-openenv-opensandbox.md](../agent-standardization/20261022_aaif-open-responses-openenv-opensandbox.md) | 確認・高。[資料1](https://aaif.io/news/agentic-ai-foundation-announces-four-new-projects) | draft解除。発表時点で計10件。加入は個別製品の安全性や実装成熟度を認証しない。機能はセキュリティ側で扱う。 |
| [20261111_gemini-decision-1.md](../agent-engineering/20261111_gemini-decision-1.md) | 確認・高。[資料1](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) | draft解除。提供者の公称全体遅延は150〜250ms、入力100万トークンあたり0.10米ドル、出力課金なし。別集計の順位は保留し、候補外の正解を含むテストを置く。 |
| [20261017_deepseek-harness.md](../agent-engineering/20261017_deepseek-harness.md) | 確認・高。[資料1](https://github.com/deepseek-ai/DeepSeek-Harness)・[資料2](https://api-docs.deepseek.com/news/news261017/) | draft解除。V4.1-Flash-1017の公式案内は0.2.1-rc.1以降を推奨。モデル単独の性能向上と区別し、実験では双方の版を固定する。 |
| [20261210_kimi-code-tower-mode.md](../agent-engineering/20261210_kimi-code-tower-mode.md) | 確認・高。[資料1](https://github.com/MoonshotAI/kimi-code/releases) | draft解除。変更記録 #5722 はJavaScriptによる統合を説明する。順序保証や権限分離の強度は個別の試験が必要。 |
| [20261022_opensandbox-aaif.md](../agent-security/20261022_opensandbox-aaif.md) | 確認・高。[資料1](https://github.com/opensandbox-group/OpenSandbox/blob/main/docs/guides/credential-vault.md)・[資料2](https://aaif.io/news/agentic-ai-foundation-announces-four-new-projects) | draft解除。AAIF加入の根拠は発表、機能の根拠は実装ガイド。利用時は通信先と秘密値が実行環境に露出しないことを別々に試験する。 |
| [20261116_openai-embedded-assessments.md](../external-evaluation/20261116_openai-embedded-assessments.md) | 確認・高。[資料1](https://openai.com/index/our-first-phase-of-embedded-assessments/) | draft解除。提供者による制度説明。外部機関自身が報告した測定結果とは別に、公表猶予とアクセス条件を記録する。 |
| [20261201_aisi-zero-energy-cyber-range.md](../external-evaluation/20261201_aisi-zero-energy-cyber-range.md) | 確認・高。[資料1](https://www.aisi.gov.uk/blog/gpt-6-astra-and-gpt-6-2-astra-solve-zero-energy-our-hardest-cyber-range-to-date) | draft解除。最速5時間18分の回は推定50米ドル、成功費用中央値は168米ドル。GPT-6 Astraは11成功とインフラ中断1件で、中断を失敗に算入しない。 |
| [20261015_muse-spark-open.md](../models-and-training/20261015_muse-spark-open.md) | 確認・高。[資料1](https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B/blob/main/README.md) | draft解除。配布条件はMuse Model License。重みへのアクセスと再配布条件、ホスト側の安全策を分けて確認する。 |
| [20261017_deepseek-v4-1-flash-1017.md](../models-and-training/20261017_deepseek-v4-1-flash-1017.md) | 確認・高。[資料1](https://api-docs.deepseek.com/news/news261017/) | draft解除。提供者のリリース情報。サーバー側のツール利用とモデル更新を分け、同じAPI名でも試験日と取得できる版を残す。 |
| [20261123_gpt-6-2-in-chatgpt.md](../models-and-training/20261123_gpt-6-2-in-chatgpt.md) | 確認・高。[資料1](https://deploymentsafety.openai.com/gpt-6-2-chatgpt/gpt-6-2-chatgpt.pdf#page=23) | draft解除。システムカードのsteerability図で10月7日版と11月23日版を比較。既定動作と明示指示が衝突する条件に限り、一般的な指示追従率と分ける。 |


## 適用と残件

- 各カテゴリのまとめと索引、ルート索引とログを更新した。既存概念の削除は行っていない。確認範囲を限定できた25件はdraftを解除し、11件はdraftを維持した。
- 安定した採用にはリンク検査の合格に加え、開発環境側の差分試験が必要。このレビューでは実配備の権限や設定を変更していない。ローカル検証と回帰テスト5件は合格。残る警告39件は未改訂文書の既存の著者ラベル。
- 日付形式の厳密化は既存コンセプトを改名する別作業にする。機械による今回の照合を人手レビューには数えない。
