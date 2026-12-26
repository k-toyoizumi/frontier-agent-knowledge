---
type: Technical Report Note
title: "OpenAI Agents API: 事前構築エージェント3種（コードレビュー/CI/セキュリティ）"
description: "社内プロンプト・スキル由来のテンプレート。読み取り専用GitHub権限を用途別に分離、サンドボックスなし、精度数値は未公表。"
tags: [openai, agents-api, code-review, least-privilege]
status: stable
stale_after: 2027-03-26T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-26T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review
    title: "Code review agent (OpenAI API docs)"
    last_modified: 2026-12-23
x-pola-company: openai
x-pola-category: agent-engineering
x-pola-published: 2026-12-23
---

# Overview
OpenAIは2026-12-23、Agents APIベータに事前構築エージェント3種を追加した。openai-code-review-v1（PRの回帰検出）、openai-ci-v1（失敗したGitHub Actionsの診断）、openai-security-v1（PRのセキュリティ回帰）。OpenAI社内ツールのプロンプト・スキル・設定を基にしたカスタマイズ可能なテンプレートで、モデル・指示・読み取り専用GitHubツールを含む。

# Key findings
- 権限は用途別に最小化: コードレビューはContents+Pull requests、CI診断はContents+Actions、セキュリティはContentsのみ。いずれも細粒度の読み取り専用トークンをVaultに保管し、既定でサンドボックスなし、読み取り専用MCP経由で接続する。マージ・承認・修正・再実行はできない。
- 入力はコミットSHAで固定する（merge_base、base_tip、head、changed_files）。レビュー前後で対象が変われば停止する。セキュリティ版は差分と読み取り許可パスを呼び出し側が渡すため、所見なしは検査範囲内でのみ有効。
- 精度・誤検出率・費用の公表数値はない。セッション単位で上書きできるが、instructionsやtoolsの上書きは全体置換になる点に注意が要る。

# Implications for agent development
- 「汎用コーディングボット1体」ではなく、問いと権限を分けた狭いエージェント群という設計は、最小権限と監査のしやすさで有利。トークンをプロンプトでなくVaultと読み取り専用MCPに閉じる形も標準形になりつつある。
- 精度未公表のテンプレートは自リポジトリで検出率と誤検出を測ってからゲート化する。

# Relations
- [エージェント工学まとめ](summary.md)
- [OpenAI Codex CLI 0.180.0](20261223_openai-codex-cli-0-180-auto-review.md)

# Citations
- OpenAI API docs, Code review agent ほか事前構築エージェントガイド, 2026-12-23. https://developers.openai.com/api/docs/guides/agents-api/prebuilt-agents/code-review
