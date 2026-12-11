---
type: Playbook
title: "Claude Codeの許可設定とSDKの確認範囲"
description: "Claude Code 2.1.325の変更履歴は保護ファイル更新失敗時の案内を記載している。"
tags: [anthropic, sdk, dev-environment, sandbox]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://github.com/anthropics/claude-code/releases/tag/v2.1.325"
  - resource: "https://code.claude.com/docs/en/changelog"
x-pola-company: anthropic
x-pola-category: dev-environment
x-pola-published: 2026-12-10
x-pola-verification: partial
---

# 要点

Claude Code 2.1.325の変更履歴は保護ファイル更新失敗時の案内を記載している。

同版にBash許可の既定変更を帰属させる根拠はない。2.1.345のauto modeにはサンドボックス内のBashも検査する変更がある。TypeScript SDKの変更日は別途確認が必要。

## 根拠と関連文書

[資料1](https://github.com/anthropics/claude-code/releases/tag/v2.1.325) ・ [資料2](https://code.claude.com/docs/en/changelog) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/dev-environment/20261210_claude-agent-sdk-changes.md)

- [開発環境への適用まとめ](summary.md)
- [開発環境ベースライン](20261212_dev-environment-baseline-v1.md)
- [スキル作成チェックリスト](20261212_skill-authoring-checklist.md)
