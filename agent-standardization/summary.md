---
type: Category Summary
title: "エージェント標準化まとめ"
description: "MCP、Agent Skills、AGENTS.md、A2A、Interoperable Context、OKFなど、エージェント間・ツール間・知識の相互運用標準に関する知識。"
tags: [agent-standardization, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:55:00+09:00 }
verified: []
x-pola-category: agent-standardization
x-pola-published: 2026-12-12
---

# Overview
エージェント標準化の現在の統合見解である。2026年12月時点で、接続（MCP）、手順（Agent Skills）、指示（AGENTS.md）、包装（Agent Plugins）、委任（A2A）、文脈移植（Interoperable Context）、知識形式（OKF）の層が分かれ、AAIFが中立的な受け皿になっている。

# Integrated view
| 層 | 標準 | 役割 | 状態 |
|---|---|---|---|
| ツール接続 | MCP 2026-07-28 | エージェントとツール/データ | ステートレス化、次回2027-03-30 |
| 手順 | Agent Skills | 再利用可能な作業手順 | AAIF寄贈済み |
| 手順配布 | Skills over MCP | サーバーから手順を配る | 仕様Beta、対応22中10 |
| 指示 | AGENTS.md | リポジトリ単位の指示 | AAIF管理 |
| 包装 | Agent Plugins | スキルとMCPサーバーの束 | v1.1ドラフト、hooks追加 |
| 委任 | A2A 1.0.0 | 独立エージェント間の連携 | AAIF Growth Stage |
| 知識 | OKF v0.3 | エージェント向け知識形式 | 適合性と検証リセット |
| 移植性 | Interoperable Context | 文脈資産の製品間移動 | 宣言段階、新仕様なし |

- 2026-12-11にPostmanがSkills over MCP対応を出荷しSHA-256マニフェスト検証を実装した。仕様変更ではなく実装進展であり、対応表の一次確認は未実施である。
- 2026-12-11のMCP参照サーバーv2.8.0／TypeScript SDK 2.5.0も仕様変更ではなく実装・セキュリティ保守で、資源上限とTOCTOU対策、脅威モデルの明示が論点になった（[MCP参照サーバーv2.8.0](20261211_mcp-servers-v2-8-0.md)）。

- 2026-12-14、Googleが発見と信頼の層（AI Catalog／ARD）を公表した。MCP・スキル・A2Aを索引し、署名付き信頼マニフェストと実行時認可の分離を核とする。仕様と実装（SAP GA等）は分けて記録し、対象7社の対応表は未確認である（[ARDとAI Catalog](20261214_ard-ai-catalog.md)）。

# Key principles
- 仕様の存在と実装の対応は別である。ホストごとの対応版と拡張を実機で確認する。
- スキルとMCPサーバーの内容は信頼できない入力である。ハッシュ、承認、権限範囲、監査ログで守る。脅威と統制の詳細はagent-securityカテゴリに置く。
- メモリと会話履歴は移植性約束の対象外であり、長期記憶は自前設計が残る。
- AAIFの中立ガバナンスはAPIスキーマ（Open Responses）、RL環境（OpenEnv）、サンドボックス（OpenSandbox）へ広がっている。

- 2026-12-18、MCP Python SDK 2.4.0がOAuthクライアントを内蔵し、サーバーからのAgent Skills公開（SHA-256検証、暫定API）を追加した。仕様改訂ではなく実装進展（[Python SDK 2.4.0](20261218_mcp-python-sdk-2-4-0.md)）。

# Open questions
- Interoperable Contextのワーキンググループが最初に拡張する標準と適合性テスト。
- Skills over MCPのホスト実装範囲と、スキルレジストリの信頼モデル。
- MCP認可の企業向け拡張と、エージェント同一性の実験的仕様の確定状況。

# Documents
- [MCP仕様 2026-07-28](20260728_mcp-specification-stateless.md)
- [MCP SEP-3398リリースカレンダー](20261014_mcp-sep-3398-release-calendar.md)
- [Agent Skills](20261022_agent-skills-aaif.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [Skills over MCP実装状況](20261207_skills-over-mcp-implementation-status.md)
- [Agent Plugins v1.1ドラフト](20261106_agent-plugins-v1-1-draft.md)
- [A2Aの現状](20261208_a2a-status.md)
- [Interoperable Context](20261207_interoperable-context.md)
- [AGENTS.md](20251209_agents-md-aaif.md)
- [AAIF新規プロジェクト](20261022_aaif-open-responses-openenv-opensandbox.md)
- [OKF v0.3](20261118_okf-v0-3.md)
- [Postman Skills over MCP](20261211_postman-skills-over-mcp.md)
- [ARDとAI Catalog：エージェント発見の信頼層](20261214_ard-ai-catalog.md)
- [AAIF: 標準が成熟するまでの橋としてのAgent Skills](20261216_aaif-agent-skills-bridge.md)
- [Anthropic: Sign in with Claude（ベータ）](20261216_anthropic-sign-in-with-claude.md)
- [Agent Plugins 1.1](20261216_agent-plugins-1-1.md): hooksとツールプロファイルの標準化。決定論的チェックを持ち運べるが、導入時の信頼境界はクライアント任せ。
- [MCP TypeScript SDK 2.6.0: 実験的EventsとTasks、Skills登録の変更](20261217_mcp-typescript-sdk-2-6-0.md)
- [Skills over MCPがClaude CodeでGA](20261218_skills-over-mcp-ga.md)
