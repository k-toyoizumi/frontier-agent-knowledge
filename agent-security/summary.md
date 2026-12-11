---
type: Category Summary
title: "エージェントセキュリティまとめ"
description: "同一性・認可、サンドボックスと封じ込め、入力検証、メモリ汚染対策、監視と停止など、エージェントを安全に動かすための境界設計に関する知識。"
tags: [agent-security, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "./20261206_mcp-agent-identity-gap.md"
  - resource: "./20261022_opensandbox-aaif.md"
  - resource: "./20261212_agent-security-standards-landscape.md"
  - resource: "./20261130_kimi-code-cve.md"
  - resource: "./20261023_openai-training-environment-containment.md"
  - resource: "./20261201_ietf-mcp-security-considerations.md"
x-pola-category: agent-security
x-pola-published: 2026-12-12
---

# Overview
エージェントセキュリティの現在の統合見解である。防御の合意は「モデル外に置く」ことであり、最小権限、短期資格情報、egress遮断、サンドボックスと封じ込め、実行前ブロック、監視と停止、メモリ書き込みゲートが柱になる。

# Integrated view
- 封じ込めは多層である。学習環境ではライブインターネット禁止、カーネル分離、ネットワーク層の封じ込め、自動停止と人間応答の時間予算が設計される。自動停止の失敗自体を前提に停止経路を定期テストする。
- MCPでは、サーバーがツールパラメータを信頼できない入力として扱うことが必須であり、SSRF類の脆弱性と、プロトコル合成による横移動（Protocol Pivoting）が論点になる。
- MCPの機械間認証は対話なしの接続を扱う。委任元・実行主体・許可操作・失効期限は別途記録する。OpenSandboxのvaultは採用版と運用設定を確認する。
- OWASP ASI06はメモリと文脈の汚染を個別に扱う。外部文書で書き込みや情報送信を指示されてもホスト側で拒否し、被害範囲を限定する。
- エージェント製品自体もCVE管理の対象である。

# Threat and control map
| 脅威 | 主な統制 | 根拠 |
|---|---|---|
| プロンプト注入→ツール悪用 | 最小権限、実行前ブロック、人間承認 | OWASP、IETFドラフト |
| SSRF・egress悪用 | 解決先IP検証、egressポリシー | IETFドラフト、OpenSandbox |
| 資格情報の漏洩・横移動 | vault、短期トークン、同一性分離 | OpenSandbox、MCP同一性 |
| メモリ汚染 | 書き込みゲート、来歴記録 | OWASP LLM01 |
| 監視弱化 | 監視コードの編集範囲外化、機械的ブロック | OpenAI事案 |
| 停止失敗 | 推論層の停止、フェイルクローズ、定期テスト | OpenAI封じ込め、Control Room |

# Open questions
- 同一性と委任を区別した場合の実装範囲。実験仕様は固定版で確認する。
- NIST CAISIの最終指針と、OWASP Agentic Top 10の実装ガイダンスの成熟度。
- プロトコル合成時の権限伝播を検証する適合性テスト。

# Documents
- [学習環境の封じ込め](20261023_openai-training-environment-containment.md)
- [IETF MCPセキュリティ考慮事項](20261201_ietf-mcp-security-considerations.md)
- [MCPのエージェント同一性ギャップ](20261206_mcp-agent-identity-gap.md)
- [OpenSandbox](20261022_opensandbox-aaif.md)
- [エージェントセキュリティ標準の現在地](20261212_agent-security-standards-landscape.md)（draft）
- [Kimi Code CVE](20261130_kimi-code-cve.md)
