---
type: Playbook
title: "スキル作成チェックリスト"
description: "Agent Skills標準に基づき、発動しやすく安全なSKILL.mdを書くための確認項目。"
tags: [skills, checklist, playbook]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://agentskills.io/specification"
  - resource: "../agent-standardization/20261207_skills-over-mcp-implementation-status.md"
  - resource: "../agent-standardization/20261106_agent-plugins-v1-1-draft.md"
x-pola-category: dev-environment
x-pola-published: 2026-12-12
---

# Overview
Agent Skills標準（SKILL.md）とSkills over MCPの知見に基づく、スキル作成と配布のチェックリストである。

# Checklist
- [ ] フォルダ名と `name` が一致し、nameは小文字・数字・ハイフンのみで1〜64文字で、先頭・末尾・連続ハイフンを含まない。
- [ ] `description` が「何をするか」と「いつ使うか」の両方を1〜1,024文字で述べている。
- [ ] 本庫の推奨目安としてSKILL.md本文が500行・5,000トークン未満で、手順、入出力例、境界条件を含む。
- [ ] 詳細は `references/` の1階層ファイルへ分け、長い参照には目次がある。スクリプトは自己完結し、役立つエラーメッセージを出す。
- [ ] 権限の事前承認（allowed-tools等）に依存する場合は、ホストごとの支援差を明記している。
- [ ] 外部配布するスキルにはマニフェストとハッシュがあり、変更時に承認が失効する運用になっている。
- [ ] スキル内の指示が、ユーザーの明示指示やプロジェクトの安全境界を上書きしないことを確認した。

- [ ] 同梱ハッシュに加え、信頼済み配布元に固定したダイジェストと照合した。変更版や未承認フックは実行しない。
- [ ] 発動例と非発動例で、対象外の案件状態を読み込まず、allowed-toolsの記載だけで権限が増えないことを確認した。

# Relations
- [開発環境への適用まとめ](summary.md)
- [Agent Skills](../agent-standardization/20261022_agent-skills-aaif.md)
- [Skills over MCP](../agent-standardization/20261124_skills-over-mcp.md)
