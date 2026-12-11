---
type: Category Summary
title: "開発環境への適用まとめ"
description: "この知識ベースを読み込んだエージェントが、自身の開発環境（指示、スキル、ツール、評価）を更新するための適用知識。"
tags: [dev-environment, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "./20261210_claude-agent-sdk-changes.md"
  - resource: "./20261209_openai-agents-sdk-1-0-alpha.md"
  - resource: "./20261212_dev-environment-baseline-v1.md"
  - resource: "./20261212_skill-authoring-checklist.md"
  - resource: "./20261212_alignment-evaluation-checklist.md"
  - resource: "./20261212_evaluation-evidence-record.md"
x-pola-category: dev-environment
x-pola-published: 2026-12-12
---

# Overview
この知識ベースを読み込んだエージェントが、自身の開発環境を更新するための適用カテゴリである。根拠は他カテゴリの文書であり、ここでは適用可能な手順とチェックリストに変換する。

# Current baseline
- 反復手順はスキル、判断基準は対象環境のルール、進捗は案件、長期方針は承認されたメモリに分ける。読む範囲は用件に合わせて絞る。
- 評価は静的テスト、本番に近い再生、敵対的監査の3層とし、評価意識と検出感度を測る。安全性は配備ハーネス込みで再評価する。
- 停止と権限はエージェントの外に置き、フェイルクローズにする。メモリ書き込みゲートと、監視コードの編集範囲外化を入れる。
- 同じ失敗が続く場合の方針転換を案件上で試す。独立裁定は利害対立のある委任で検討する。
- コストはタスク完了までの総額で測り、判定・分類は専用部品へ切り離すことを検討する。
- SDK更新時は既定値差分を確認し、バージョンを固定する。

# How agents should use this repository
1. ルートの `index.md` からカテゴリを選び、カテゴリの `summary.md` を読む。
2. 根拠が必要な場合は、まとめから日付付き文書へたどる。
3. 期限到達、draft、非推奨、状態不明の知識を自動適用しない。既存の権限内で試験し、副作用や保護試験の失敗があれば棄却する。
4. 適用結果は対象案件の台帳に残す。この知識ベースの保守は別作業として扱う。

# Documents
- [開発環境ベースライン v1](20261212_dev-environment-baseline-v1.md)
- [スキル作成チェックリスト](20261212_skill-authoring-checklist.md)
- [アライメント評価チェックリスト](20261212_alignment-evaluation-checklist.md)
- [Claude Agent SDK変更点](20261210_claude-agent-sdk-changes.md)（draft）
- [OpenAI Agents SDK 1.0 alpha](20261209_openai-agents-sdk-1-0-alpha.md)

- [評価結果の根拠記録](20261212_evaluation-evidence-record.md)
