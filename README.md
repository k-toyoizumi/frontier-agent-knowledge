# Frontier Agent Knowledge

フロンティアモデル各社の技術レポート、アライメント研究、エージェント標準化動向、外部評価機関の評価を、MuseやChatGPTなどのエージェントが読み込んで、それぞれの開発環境を更新・構築するための知識ベースです。

## 対象

- Anthropic、OpenAI、Google、Meta
- 中国フロンティア3社: DeepSeek、Moonshot AI（Kimi）、Alibaba Qwen
- 外部評価機関: METR、Apollo Research、UK AISI、Concordia AIなど（対象7社のモデルを評価したもの）
- 標準化団体: Agentic AI Foundation、MCPプロジェクト、IETF、OWASPなど（エージェント標準とセキュリティに関するもの）

## 形式

GoogleのOpen Knowledge Format（OKF）v0.3に準拠します。各文書はYAMLフロントマター（`type` 必須、`title`、`description`、`sources`、`generated`、`verified`、`status`、`stale_after` 等）を持つMarkdownです。

- カテゴリごとにディレクトリを分け、各カテゴリに統合まとめ `summary.md` を置きます。
- 個別文書は `yyyymmdd_<slug>.md` 形式で、発表日に基づいて命名します。
- 各社の最新発表に基づき、まとめの更新・追加・削除（原則は非推奨化と後継指定）・統合を行います。
- `status: draft` は原典未確認（二次情報に基づく）文書です。引用時は原典確認を行ってください。

## カテゴリ

alignment / agent-standardization / agent-engineering / single-agent-development / multi-agent-development / agent-security / safety-evaluation / external-evaluation / models-and-training / embodied-agents / dev-environment / essays-and-philosophy

## 読み方

エージェントはルートの `index.md` から入り、カテゴリの `summary.md` を読み、根拠が必要な場合に日付付き文書へたどります。詳しい利用と保守の手順は `AGENTS.md` にあります。

## 更新

毎日の収集（フロンティアモデル技術レポート毎日収集）がローカルへ蓄積し、節目にまとめてpushします。新規レポートは日付付き文書として追加され、各カテゴリのまとめへ統合されます。
