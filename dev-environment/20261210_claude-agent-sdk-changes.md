---
type: Playbook
title: "Claude Agent SDK / Claude Code 後期2026の変更点"
description: "サンドボックス既定の変更とスキル実行前フックの追加により、バージョン固定と明示設定が必須になった。"
tags: [anthropic, sdk, dev-environment, sandbox]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: claude-sdk-changes
    resource: https://docs.anthropic.com
    title: "Claude Code / Agent SDK changelogs"
    author: Anthropic
    last_modified: 2026-12-10
x-pola-company: anthropic
x-pola-category: dev-environment
x-pola-published: 2026-12-10
x-pola-verification: secondary-only
---

# Overview
2026年11月14日から12月10日のClaude CodeとAgent SDKの連続リリースで、エージェント基盤の前提が変わる変更が入った。

# Key changes
- Claude Code 2.1.325（11月14日）: サンドボックス化Bashが既定で通常の許可フローに従うよう変更された（従来動作は明示設定で戻せる）。`.claude`配下の設定・スキル・フックへの書き込みをサンドボックスが拒否する。
- Agent SDK TS（11月24日頃）: `PreSkillShellCommand`フック追加、`setPermissionMode()`の戻り値変更（破壊的）。
- 12月1日: 1M文脈モデルの自動圧縮既定が約400Kへ低下。12月10日: 設定をコマンドラインでなく初期化時に送る方式と、SessionStore適合性テスト用パッケージが追加された。
- Claude Code 2.1.335（12月3日）: 中断主体を示す`Interrupt`フックが追加された。

# Verification status
Anthropic公式ドキュメントと変更履歴の二次要約で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- サンドボックス既定の変更は自動化の前提を変えるため、バージョン固定と明示設定が必須である。
- スキル実行前のフックは、スキル由来コマンドの監査点として使える。
- SDK更新時は既定値と戻り値の差分を必ず確認する。

# Relations
- [開発環境への適用まとめ](summary.md)
- [開発環境ベースライン](20261212_dev-environment-baseline-v1.md)
- [スキル作成チェックリスト](20261212_skill-authoring-checklist.md)

# Citations
- Anthropic Claude Code / Agent SDK changelogs, 2026-11-14 to 2026-12-10 (secondary summary checked 2026-12-12).
