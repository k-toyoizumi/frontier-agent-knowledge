---
type: Engineering Note
title: "Anthropic: Claude Codeベストプラクティスの再考（プロンプトから環境設計へ）"
description: "長時間セッション時代のベストプラクティスは、指示・承認・確認・起動を人間からモデル／ハーネス／環境へ移す設計。不要な指示の削除、auto mode、denyルール、サンドボックス、クラウド実行、合格チェック、CI、新鮮なレビュアー、オーケストレーション。"
tags: [anthropic, claude-code, agent-engineering, best-practices, harness]
status: stable
stale_after: 2027-03-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T22:30:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://claude.dev/blog/rethinking-claude-code-best-practices/
    title: "Rethinking Claude Code best practices"
    author: Anthropic (Claude Code team)
    last_modified: 2026-12-17
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-17
---

# Overview
Anthropic公式ブログ（claude.dev）が2026-12-17に、Claude Codeのベストプラクティスの転換をまとめた。従来は「正しくプロンプトし、十分な文脈を与える」ことが中心だったが、モデルが意図を理解して数時間走れるようになった現在は「長時間セッションが安全に走り、自分の検証を通る品質になる環境（setup）を整える」ことが中心になる、という主張である。人間がループから外れる場所では、代わりにモデル、ハーネス（Claude Code自体）、環境（ラップトップ、サンドボックス、クラウド）のいずれかが担う必要がある。構成は steering（操舵）、approving（承認）、checking（確認）、orchestrating（起動と統括）の4部。

# Key findings
- 指示の削減: 新しいモデルに古い指示（IMPORTANT、NEVER等の大文字強調、コード構造の説明、手順の逐次指示、数か月前の失敗への対処）を残すと、かえって逸脱の原因になる。CLAUDE.mdにはコードから見えないこととテスト実行コマンドだけを残し、残す規則には理由を添える。絶対に破れない規則は指示ではなく deny ルール、フック、CIチェックで強制する。指示監査用に `/doctor prompt-audit` が提供される。
- 承認の委任: auto mode（別モデルによる分類器）が既定の権限モードになり、危険コマンドの検出では人間の承認クリック（検出率約14%）より分類器（約89%阻止）が優れたという自社研究（2026-08、1,053人）を引く。ただし分類器はモデル依存で保証ではなく、本番インフラ変更等は人間が見る。古い allow ルールは分類器を素通りさせるため棚卸しが必要で、信頼範囲は `autoMode` 設定（environment / allow / soft_deny / hard_deny）で言葉で宣言する。
- 取り消せない操作の決定論的統制: 判断基準は「一度間違えたら取り戻せるか」。コードの誤りは戻せるが、未コミット変更の破棄や秘密鍵の読み取りは戻せない。後者は deny ルール（.env読み取り、git reset --hard、merge、publish等）で分類器より前に遮断する。ただしBashルールはコマンド文字列しか見ず、別表記やスクリプト経由はすり抜ける。
- 環境による封じ込め: 許可判定はツール呼び出しが走るかどうかしか決めず、依存パッケージ等の「自分が書いていないコード」の副作用は止められない。サンドボックスはOSレベルで読み取り・書き込み・接続先を制限するが、セキュリティ境界ではないと明言される。長時間セッションはクラウドの使い捨てマシンで走らせ、秘密情報そのものを置かない。鍵は最小権限、既定ブランチ保護、ネットワーク秘密（エージェントに見せずに付与）で「機械の外へ出るもの」を制限する。
- 確認の機械化: 完了の定義を受入テストとして先に書き（人間がレビューするのはテスト側）、verifyスキルで実際にアプリを動かし、Stopフックでチェック合格まで終了を許さない。フックの終了コード1は「フック故障」と解釈されるため、失敗は終了コード2で返す必要がある。チェック自体（テスト、フック、check.sh）はエージェントが編集できないよう deny とCODEOWNERSで保護し、CIが全PRに同一チェックを課す。
- レビューの分離: 書いたエージェントに自分の仕事をレビュー・承認させない。新鮮な文脈のレビュアーが問題を見つけ、作業エージェントが直し、事前に書いた規則がマージ可否を決める、という3分割。REVIEW.mdで「このリポジトリでの失敗の意味」と証拠要求、nit上限を宣言する。レビュー往復の暴走（50回超の事例）への上限設定も含む。
- オーケストレーション: 主セッション（coordinator）がタスクごとにスレッドを起動し、報告だけを受け取る形へ移行中（Projects、ベータ）。ただしクラウドスレッドはリポジトリの deny ルールとフックを読まないため、CIとレビューが最後の砦になる。定期実行・イベント起動も可能。

# Implications for agent development
- 指示ファイルは「モデルがコードや環境から推測できないこと」だけに絞り、モデル更新のたびに古い指示を棚卸しする。強調表現の乱用は新しいモデルでは逆効果になりうる。
- 硬い規則はプロンプトではなく決定論的な仕組み（deny、フック、CI、検証スクリプト）へ移す。プロンプト内の never/always は依然モデル依存である。
- 承認は分類器や事前宣言した信頼範囲へ委任し、人間は取り消せない操作と最終確認に集中する。古い許可の棚卸しを定期的に行う。
- 検証は「エージェントが自己申告する完了」ではなく、合格・不合格が機械的に決まるチェック（受入テスト、検証スクリプト、読み戻し）で定義し、チェック自体をエージェントの編集範囲外に置く。
- 生成とレビューを分離する。書いた主体とは別の文脈で確認し、指摘には根拠（ファイルと行、原典）を要求し、往復回数に上限を置く。
- 長時間・無人実行では、秘密情報を実行環境に置かない、鍵の権限を最小化する、ネットワーク到達先を宣言する、といった環境側の封じ込めが指示より効く。

# Relations
- [エージェント工学まとめ](summary.md)
- [Anthropic async tools](20261209_anthropic-async-tools.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- Rethinking Claude Code best practices, Anthropic (claude.dev), checked 2026-12-17. https://claude.dev/blog/rethinking-claude-code-best-practices/
