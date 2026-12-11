---
type: Category Summary
title: "エージェント標準化まとめ"
description: "MCP、Agent Skills、AGENTS.md、A2A、Interoperable Context、OKFなど、エージェント間・ツール間・知識の相互運用標準に関する知識。"
tags: [agent-standardization, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "./20261014_mcp-sep-3398-release-calendar.md"
  - resource: "./20261207_skills-over-mcp-implementation-status.md"
  - resource: "./20261106_agent-plugins-v1-1-draft.md"
  - resource: "./20261022_aaif-open-responses-openenv-opensandbox.md"
  - resource: "./20260728_mcp-specification-stateless.md"
  - resource: "./20261022_agent-skills-aaif.md"
  - resource: "./20261124_skills-over-mcp.md"
  - resource: "./20261208_a2a-status.md"
  - resource: "./20261207_interoperable-context.md"
  - resource: "./20251209_agents-md-aaif.md"
  - resource: "./20261118_okf-v0-3.md"
x-pola-category: agent-standardization
x-pola-published: 2026-12-12
---

# Overview
エージェント標準化の現在の統合見解である。2026年12月時点で、接続（MCP）、手順（Agent Skills）、指示（AGENTS.md）、包装（Agent Plugins）、委任（A2A）、文脈移植（Interoperable Context）、知識形式（OKF）の層が分かれ、AAIFが中立的な受け皿になっている。

# Integrated view
| 層 | 標準 | 役割 | 状態 |
|---|---|---|---|
| ツール接続 | MCP | エージェントとツール・データ | 原則6か月ごと、次回目標2027-03-30 |
| 手順 | Agent Skills | 再利用可能な作業手順 | AAIF寄贈済み |
| 手順配布 | Skills over MCP | サーバーから手順を配る | ホスト対応は公式表と対象版で確認 |
| 指示 | AGENTS.md | リポジトリ単位の指示 | AAIF管理 |
| 包装 | Agent Plugins | スキルとMCPサーバーの束 | v1.1ドラフト、hooks追加 |
| 委任 | A2A 1.0.0 | 独立エージェント間の連携 | AAIF Growth Stage |
| 知識 | OKF v0.3 | エージェント向け知識形式 | 適合性と検証リセット |
| 移植性 | Interoperable Context | 文脈資産の製品間移動 | 宣言段階、新仕様なし |

# Key principles
- 仕様の存在と実装の対応は別である。ホストごとの対応版と拡張を実機で確認する。
- スキルとMCPサーバーの内容は信頼できない入力である。ハッシュ、承認、権限範囲、監査ログで守る。脅威と統制の詳細はagent-securityカテゴリに置く。
- メモリと会話履歴は移植性約束の対象外であり、長期記憶は自前設計が残る。
- AAIFの中立ガバナンスはAPIスキーマ（Open Responses）、RL環境（OpenEnv）、サンドボックス（OpenSandbox）へ広がっている。

# Open questions
- Interoperable Contextのワーキンググループが最初に拡張する標準と適合性テスト。
- Skills over MCPのホスト実装範囲と、スキルレジストリの信頼モデル。
- MCP認可の企業向け拡張と、エージェント同一性の実験的仕様の確定状況。

# Documents
- [MCP仕様 2026-07-28](20260728_mcp-specification-stateless.md)
- [MCP SEP-3398リリースカレンダー](20261014_mcp-sep-3398-release-calendar.md)
- [Agent Skills](20261022_agent-skills-aaif.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [Skills over MCP実装状況](20261207_skills-over-mcp-implementation-status.md)（draft）
- [Agent Plugins v1.1ドラフト](20261106_agent-plugins-v1-1-draft.md)（draft）
- [A2Aの現状](20261208_a2a-status.md)
- [Interoperable Context](20261207_interoperable-context.md)
- [AGENTS.md](20251209_agents-md-aaif.md)
- [AAIF新規プロジェクト](20261022_aaif-open-responses-openenv-opensandbox.md)
- [OKF v0.3](20261118_okf-v0-3.md)
