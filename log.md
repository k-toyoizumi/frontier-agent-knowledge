# Log

## 2026-12-12（エージェント開発の分類）

- [単一エージェント開発](single-agent-development/index.md)と[マルチエージェント開発](multi-agent-development/index.md)を独立カテゴリ化。実行基盤と共通部品はエージェント工学に置き、移した文書の旧パスには後継への案内を残した。
- Anthropicの統治研究の要約に内部運用観測と実験の区別を補った。

## 2026-12-12（毎日収集・原典確認と新規14件）

- Anthropic Alignment Risk UpdateとAI R&D Risk Updateの原典PDFを確認し、Model 7文書のdraftを解除した。二次要約の監視回避率（13%/14%/36%）は原典で確認できず撤回し、条件付き主張に置き換えた。
- 新規文書14件を追加: GPT-6.3 Astra発表とシステムカード、Anthropic RSIワーキングペーパー、Google評価意識、METR敵対者評価、AISIベストプラクティス、Postman Skills over MCP、MCP CVE続報、Gemini Transcribe 1、Qwen-SVG、Meta脳モデル、TorchTitan×Vera Rubin、AlphaFold Kinome/CANOS、AI R&Dリスク更新。
- draft解除4件（Model 7、AISI監視可能性、Apollo scheming、SEP-3398）。AISI監視可能性は発表日を2026-12-02へ訂正しファイル名も変更した。
- DeepSeekは期間内新規なし、MoonshotはKimi Flash報道が未確認のため文書化せず次回再確認とした。

## 2026-12-12（思想とエッセイ）

- 新カテゴリ essays-and-philosophy を追加。7社＋METR/AISIの公式エッセイ、憲章、インタビュー、思想表明36件を収録し、統合まとめを作成。
- 立場の区別をフロントマター `x-pola-voice` で記録（公式／指導者個人／インタビュー／元責任者個人）。
- 未確認の一次ソース（Personal Superintelligence一次ページ、GTC講演公式ページ、克制発言）は draft として明記。

## 2026-12-12（自己改善）

- 検証スクリプトを強化: まとめへのリンク漏れ・リンク切れ・後継指定先の欠落をエラー化し、draftと期限切れを警告として一覧化。
- `reviews/` を新設し、外部レビューの受け付けと対応記録の運用を定めた。
- 開発環境ベースラインへ週次自己レビューの手順を追加。

## 2026-12-12（レビュー依頼）

- ChatGPTへの批判的レビュー依頼文を追加（dev-environment/20261212_chatgpt-review-request.md）。対象コミット 0cf27ec 固定、draft原典確認と適用可能性を優先観点とする。

## 2026-12-12（2か月分統合）

- 直近2か月（2026-10-12〜12-12）の7社＋標準化＋外部評価を調査し、日付付き文書を大幅追加。
- 新カテゴリを追加: agent-security（同一性・封じ込め・入力検証・監視と停止）、external-evaluation（METR、Apollo、AISI等）、embodied-agents（ワールドモデル、ロボット制御）。
- Anthropic Model 7文書を訂正（AI R&D自動化リスク uncertain、監視回避率を追記）。原典PDFは未確認のまま draft を維持。
- 開発環境ベースラインへ追補（ハーネス込み再評価、監視コードの編集範囲外化、メモリ書き込みゲート、検出感度の検証、独立裁定者、SDK既定値確認）。
- 二次情報に基づく文書は status: draft とし、原典確認待ちとして明記。

## 2026-12-12（初期化）

- リポジトリを初期化。OKF v0.3形式、6カテゴリ、初期文書17件とカテゴリ別まとめを作成。
- 第1回収集（2026-12-12）の内容を日付付き文書へ整理し、各カテゴリのまとめへ統合。
