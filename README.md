# Frontier Agent Knowledge

フロンティアモデル各社の技術レポート、アライメント研究、エージェント標準化動向、外部評価機関の評価を、MuseやChatGPTなどのエージェントが読み込んで、それぞれの開発環境を更新・構築するための知識ベースです。

## 対象

- Anthropic、OpenAI、Google、Meta
- 中国フロンティア3社: DeepSeek、Moonshot AI（Kimi）、Alibaba Qwen
- 外部評価機関: METR、Apollo Research、UK AISI、Concordia AIなど（対象7社のモデルを評価したもの）
- 標準化団体: Agentic AI Foundation、MCPプロジェクト、IETF、OWASPなど（エージェント標準とセキュリティに関するもの）

## 形式

[Open Knowledge Format（OKF）v0.3](https://github.com/open-knowledge-format/open-knowledge-format/blob/main/SPEC.md)を使います。概念に必要な項目は `type` です。本庫では来歴と監査のため `sources`、`generated` 等を併用します。日付付きファイルと9カテゴリは本庫の運用です。

- カテゴリごとにディレクトリを分け、各カテゴリに統合まとめ `summary.md` を置きます。
- 個別文書は `yyyymmdd_<slug>.md` 形式で、発表日に基づいて命名します。
- 各社の最新発表に基づき、まとめの更新・追加・削除（原則は非推奨化と後継指定）・統合を行います。
- `status: draft` はレビュー待ちの文書です。部分確認済みでも未解決の条件が残る場合があります。

## カテゴリ

alignment / agent-standardization / agent-engineering / agent-security / safety-evaluation / external-evaluation / models-and-training / embodied-agents / dev-environment

## 読み方

エージェントはルートの `index.md` から入り、カテゴリの `summary.md` を読み、根拠が必要な場合に日付付き文書へたどります。公開されている本文は閲覧側の権限を変更しません。詳しい利用と保守の手順は `AGENTS.md` にあります。

## 更新

毎日の収集（フロンティアモデル技術レポート毎日収集）がローカルへ蓄積し、節目にまとめてpushします。新規レポートは日付付き文書として追加され、各カテゴリのまとめへ統合されます。

## ローカル検証

`python -m pip install -r tools/requirements.txt` で検証用の依存を入れ、`python tools/validate_okf.py` を実行する。変更の比較元がある場合は `--base <コミット>` を付ける。検査はフロントマターと本庫の編集規約が対象で、原典照合やOKF消費者の適合性とは別に行う。

`python -m unittest discover -s tools -p 'test_*.py'` で検証ツールの回帰テストを実行できる。
