---
type: Engineering Note
title: "Anthropic async tools GA"
description: "遅いカスタムツールを running 結果で先に返し、結果を後続ターンで届ける非同期ツール実行。Messages APIでGA、Managed Agentsで公開ベータと報じられる。"
tags: [anthropic, async-tools, agent-engineering, tool-use]
status: stable
stale_after: 2027-01-14T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-14T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://claude.com/changelog/async-tools-keep-claude-working
    title: "Async tools let Claude keep working while tools run"
    author: Anthropic
    last_modified: 2026-12-09
  - id: secondary
    resource: https://agentscamp.com/news/2026-12-11-anthropic-async-tools-messages-api
    title: "Anthropic Launches Async Tools on the Messages API and Managed Agents (secondary)"
    author: AgentsCamp (secondary)
    last_modified: 2026-12-11
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-09
---

# Overview
Anthropicが2026年12月9日に async tools を Messages API で一般提供（GA）、Claude Managed Agents で公開ベータとして出した、。2026-12-17に公式changelogで原典確認済み（Messages APIでGA、Managed Agentsで公開ベータ、Opus 4.8以降、バッチ対象外）。対象は数分かかるカスタムツールで、Claude Opus 4.8以降の対応モデルが前提とされる。

# Key findings
- Messages API側はステートレスで、アプリがループを所有する。遅いツール呼び出しには「running」の結果を先に返し、Claudeは他の作業を続け、実結果は後続のユーザーメッセージで届ける。待つしかない場面では宣言済みの `wait` ツール（`max_wait_seconds`）で明示的に一時停止する。
- APIは接続を保持せず、実行中ジョブの一覧も持たない。タイムアウト、再試行、承認、待機上限の執行はすべてアプリ側コードの責務になる。バッチリクエストは対象外、サーバーツールやMCPコネクタツールは非同期化できないと報じられる。
- Managed Agents側はサーバーがループを所有し、セッション作成時に有効化する。サブエージェントもツール実行中に作業を継続できる。
- セキュリティ面の変化として、結果が何ターンも遅れて届くため、別のツールが返した未信頼テキスト（メール、チケット、ビルドログ、取得ページ）が保留中の承認やツール出力を装う間接プロンプトインジェクションの余地が広がると、ドキュメントが注意喚起していると報じられる。

# Verification status
2026-12-17に公式原典（claude.com changelog）で確認し、draftを解除した。対応モデルの詳細一覧とプラットフォーム別提供範囲はドキュメント側の確認が残る。

# Implications for agent development
- 長時間ツールは「同期呼び出しで固まる」前提を捨て、ジョブ台帳（呼び出しID、開始時刻、期限、承認状態）をアプリ側で持つ設計が標準になる。
- 遅延結果は信頼境界を越えて届く入力として扱い、どの呼び出しへの応答かをIDで照合し、本文中の「承認済み」等の主張を鵜呑みにしない。
- 待機は無言の停止ではなく明示的な `wait` として宣言し、上限をアプリ側で執行する。

# Relations
- [エージェント工学まとめ](summary.md)
- [マルチエージェント統治](20261209_anthropic-multi-agent-governance.md)

# Citations
- Anthropic Launches Async Tools on the Messages API and Managed Agents, AgentsCamp, 2026-12-11 (secondary, checked 2026-12-14).
