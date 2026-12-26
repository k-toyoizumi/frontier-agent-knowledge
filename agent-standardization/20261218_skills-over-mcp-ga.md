---
type: Technical Report Note
title: "Skills over MCPがClaude CodeでGA"
description: "Claude Code v2.1.353（2026-12-18）でMCPサーバー提供スキルが一般提供に。Team/Enterpriseは2027-01-21に既定有効化予定。仕様改訂ではなく実装進展。"
tags: [mcp, agent-skills, anthropic, claude-code]
status: stable
stale_after: 2027-03-21T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-21T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://code.claude.com/docs/en/changelog
    title: "Claude Code changelog"
    author: Anthropic
    last_modified: 2026-12-18
  - id: secondary
    resource: https://dev.classmethod.jp/en/articles/20261219-cc-updates-v2-1-353/
    title: "Key Updates in Claude Code v2.1.353"
    author: Classmethod
    last_modified: 2026-12-18
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-12-18
---

# Overview
2026年11月24日の公開ベータを経て、Claude Code v2.1.353（2026年12月18日）で「Skills from MCP servers are now generally available」と変更履歴に明記されたとAnthropic公式変更履歴（2026-12-18、Changed欄）で確認した（2026-12-21週次レビューで原典確認）。

# Key findings
- MCPサーバーがツールと並んでSKILL.md中心のスキルを提供し、名前と説明だけ先に見せて本文は必要時に読む（progressive disclosure）。名前は`<server>:<skill>`。
- Pro/Max/Ultraは既定有効。Team/Enterpriseは組織有効化まで無効で、2027年1月21日に既定有効化予定とされる。`claude -p`とAgent SDKでは使えないとされる。
- スキルはサーバー側でいつでも変わり、コード実行を指示しうる。信頼境界はサーバー単位であり、スキャン対象・上限（16MiB/512ファイル等）は二次情報による。
- これは仕様の変更ではなく主要ホスト1社の実装GAである。他ホスト（OpenAI/Google/Meta）の対応は未確認。

# Verification status
2026-12-21に公式変更履歴でGAの1行を確認しdraft解除。プラン条件・上限等の詳細は二次情報によるため、その旨を本文に明記したまま扱う。

# Implications for agent development
- スキル配布がリポジトリのレビューを経ずに更新される経路になる。サーバー単位の許可・拒否（Skill(mcp__...)）と、更新差分の監視を運用に入れる。
- 既定有効化の日付（2027-01-21）を組織設定の棚卸し期限として扱う。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [MCP Python SDK 2.4.0](20261218_mcp-python-sdk-2-4-0.md)

# Citations
- Anthropic, "Claude Code changelog", 2026-12-18. https://code.claude.com/docs/en/changelog
- Classmethod, "Key Updates in Claude Code v2.1.353", 2026-12-18. https://dev.classmethod.jp/en/articles/20261219-cc-updates-v2-1-353/
