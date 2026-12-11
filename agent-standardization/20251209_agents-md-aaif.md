---
type: Standard Note
title: "AGENTS.md: リポジトリ指示の標準"
description: "AGENTS.mdはコーディングエージェント向けのリポジトリ指示ファイルで、AAIFが管理する事実上の標準である。"
resource: https://agents.md
tags: [agents-md, standard, openai, aaif]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: agents-md
    resource: https://agents.md
    title: "AGENTS.md"
    author: Agentic AI Foundation
    last_modified: 2025-12-09
x-pola-company: openai
x-pola-category: agent-standardization
x-pola-published: 2025-12-09
---

# Overview
AGENTS.mdは、リポジトリに置くMarkdownファイルで、ビルド手順、テスト、規約、アーキテクチャなどをコーディングエージェントへ伝える。「エージェント向けREADME」と説明される。

# Key findings
- 必須フィールドやフロントマターはなく、素のMarkdownである。モノレポではネスト配置でき、編集対象に最も近いファイルが優先される。明示的なユーザープロンプトがすべてに優先する。
- OpenAI Codex、Amp、Google Jules、Cursor、Factoryなどの協働から生まれ、2025年12月9日にAAIFの創設プロジェクトとして寄贈された。
- 公式サイトでは6万超のオープンソースプロジェクトで使われ、Codex、Gemini CLI、GitHub Copilot、Cursorなど多くのツールが対応する。

# Implications for agent development
- ツールに依存しない指示はAGENTS.mdに集約し、ツール固有の設定だけを各ツール側に残す（80/20の目安）。
- AGENTS.mdには、ビルド・テスト・lintコマンド、コード規約、セキュリティ境界、Gitワークフローを書く。500行未満に保つことが推奨される。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Interoperable Context](20261207_interoperable-context.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- AGENTS.md official site; AAIF founding announcement, 2025-12-09.
