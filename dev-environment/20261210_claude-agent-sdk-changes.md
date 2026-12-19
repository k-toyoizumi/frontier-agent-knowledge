---
type: Playbook
title: "Claude Agent SDK / Claude Code 後期2026の変更点"
description: "サンドボックス既定の変更とスキル実行前フックの追加により、バージョン固定と明示設定が必須になった。"
tags: [anthropic, sdk, dev-environment, sandbox]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://code.claude.com/docs/en/changelog
    title: "Claude Code changelog"
    author: Anthropic
    last_modified: 2026-12-10
  - id: claude-sdk-changes
    resource: https://code.claude.com/docs/en/changelog
    title: "Claude Code / Agent SDK changelogs"
    author: Anthropic
    last_modified: 2026-12-10
x-pola-company: anthropic
x-pola-category: dev-environment
x-pola-published: 2026-12-10
---

# Overview
2026年11月14日から12月10日のClaude CodeとAgent SDKの連続リリースで、エージェント基盤の前提が変わる変更が入った。

# Key changes
- Claude Code 2.1.325（11月13日）: サンドボックス化Bashが既定で通常の許可フローに従うよう変更された（従来動作は明示設定で戻せる）。`.claude`配下の設定・スキル・フックへの書き込みをサンドボックスが拒否する。
- Claude Code 2.1.332／Agent SDK TS 0.3.332（11月24〜25日）: MCPサーバー由来スキル（beta）と`PreSkillShellCommand`フック追加、`setPermissionMode()`が有効なモードを返すよう変更（`Promise<void>`として保持するコードはコンパイル破壊）。
- 12月上旬: 1M文脈モデルの自動圧縮既定が約400Kへ低下（段階的展開、`-p`とSDK実行を含む）。
- Claude Code 2.1.335（12月3日）: 中断主体を示す`Interrupt`フックが追加された。

# Verification status
2026-12-17に原典確認済み。Anthropic公式Claude Code changelogで、2.1.325のサンドボックス既定変更、2.1.332のPreSkillShellCommand、12月3日のInterruptフック、自動圧縮約400Kを確認し、draftを解除した。旧版にあった「設定の初期化時送信」「SessionStore適合性テスト」は原典で確認できなかったため削除した。

# Implications for agent development
- サンドボックス既定の変更は自動化の前提を変えるため、バージョン固定と明示設定が必須である。
- スキル実行前のフックは、スキル由来コマンドの監査点として使える。
- SDK更新時は既定値と戻り値の差分を必ず確認する。

# Relations
- [開発環境への適用まとめ](summary.md)
- [開発環境ベースライン](20261212_dev-environment-baseline-v1.md)
- [スキル作成チェックリスト](20261212_skill-authoring-checklist.md)

# Citations
- Anthropic Claude Code / Agent SDK changelogs, 2026-11-14 to 2026-12-10 (primary changelog checked 2026-12-17).
