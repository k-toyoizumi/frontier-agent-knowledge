---
type: Category Summary
title: "エージェントセキュリティまとめ"
description: "同一性・認可、サンドボックスと封じ込め、入力検証、メモリ汚染対策、監視と停止など、エージェントを安全に動かすための境界設計に関する知識。"
tags: [agent-security, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:55:00+09:00 }
verified: []
x-pola-category: agent-security
x-pola-published: 2026-12-12
---

# Overview
エージェントセキュリティの現在の統合見解である。防御の合意は「モデル外に置く」ことであり、最小権限、短期資格情報、egress遮断、サンドボックスと封じ込め、実行前ブロック、監視と停止、メモリ書き込みゲートが柱になる。

# Integrated view
- 封じ込めは多層である。学習環境ではライブインターネット禁止、カーネル分離、ネットワーク層の封じ込め、自動停止と人間応答の時間予算が設計される。自動停止の失敗自体を前提に停止経路を定期テストする。
- MCPでは、サーバーがツールパラメータを信頼できない入力として扱うことが必須であり、SSRF類の脆弱性と、プロトコル合成による横移動（Protocol Pivoting）が論点になる。
- エージェント自身の同一性は標準化が遅れており、当面はSPIFFEや短期トークンなど下位層で賄う。資格情報はvault経由で短命の委任として渡す設計（OpenSandbox）が進んでいる。
- OWASPは永続メモリ汚染と自律ツール実行の複合を主眼に置く。プロンプト注入に確実な防止策はないため、被害範囲の限定が防御になる。
- エージェント製品自体もCVE管理の対象である。

- 2026-12-09のMCP CVE（Kong間接注入、CircleCI Host検証欠如）は、ツール出力に攻撃者制御データが混ざる経路と秘密情報を出力に含める設計の組み合わせが事故になることを示した。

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
- エージェント同一性の実験的仕様（DPoP、Workload Identity Federation）の確定時期。
- NIST CAISIの最終指針と、OWASP Agentic Top 10の実装ガイダンスの成熟度。
- プロトコル合成時の権限伝播を検証する適合性テスト。

# Documents
- [学習環境の封じ込め](20261023_openai-training-environment-containment.md)
- [IETF MCPセキュリティ考慮事項](20261201_ietf-mcp-security-considerations.md)
- [MCPのエージェント同一性ギャップ](20261206_mcp-agent-identity-gap.md)
- [OpenSandbox](20261022_opensandbox-aaif.md)
- [エージェントセキュリティ標準の現在地](20261212_agent-security-standards-landscape.md)
- [Kimi Code CVE](20261130_kimi-code-cve.md)
- [MCP CVE続報](20261209_mcp-cve-kong-circleci.md)
