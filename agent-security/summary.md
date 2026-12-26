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

- 2026-12-09のMCP CVE（Kong間接注入、CircleCI Host検証欠如）は、ツール出力に攻撃者制御データが混ざる経路と秘密情報を出力に含める設計の組み合わせが事故になることを示した。原典確認（2026-12-13）では両件とも修正は数か月前で、CircleCIの正しい番号はCVE-2026-95857/95858だった（[MCP CVE続報](20261209_mcp-cve-kong-circleci.md)）。
- 2026-12-11開示のPostHog侵害は、MCPサーバーから内部サービスへの到達可能性と、平文で送られた第三者AIキーの混入が連鎖した実例である（[PostHog侵害](20261211_posthog-mcp-attack.md)）。

# Threat and control map
| 脅威 | 主な統制 | 根拠 |
|---|---|---|
| プロンプト注入→ツール悪用 | 最小権限、実行前ブロック、人間承認 | OWASP、IETFドラフト |
| SSRF・egress悪用 | 解決先IP検証、egressポリシー | IETFドラフト、OpenSandbox |
| 資格情報の漏洩・横移動 | vault、短期トークン、同一性分離 | OpenSandbox、MCP同一性 |
| メモリ汚染 | 書き込みゲート、来歴記録 | OWASP LLM01 |
| 監視弱化 | 監視コードの編集範囲外化、機械的ブロック | OpenAI事案 |
| 停止失敗 | 推論層の停止、フェイルクローズ、定期テスト | OpenAI封じ込め、Control Room |

- 2026-12-10のzotero-mcp-server侵害は、正規リリース経路と来歴証明を通過したマルウェアであり、発見・配布の信頼は署名だけでなく差分確認と固定が要る。Vite欠陥悪用ではAIコーディング認証情報自体が窃取標的になった（2026-12-21に二次情報の合意として固定しdraft解除、Vite修正版は8.2.6以降へ訂正）。

- 2026-12-17、Anthropic FlashProve更新で推論証明が最大30倍高速化し、セーフガード実行の証明とアーキテクチャ秘匿が加わった。独立監査なしの研究プロトタイプであり、証明範囲は乖離スコア上限まで（[FlashProve更新](20261217_anthropic-flashprove-update.md)）。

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
- [zotero-mcp-server 0.18.1侵害：正規パイプライン経由のマルウェア](20261210_zotero-mcp-supply-chain.md)
- [Vite CVE-2026-140097悪用：AIコーディング認証情報が標的](20261214_vite-cve-agent-credentials.md)
- MCPサーバーの認証fail-open（CVE-2026-48814、draft）は、修正が起動経路ごとに検証されなければ残ることを示す。
- [MCP認証欠陥CVE（draft）](20261215_mcp-cve-network-ai-miniorange.md)
- [Google: Gemini TitaniumとFairwind Beacon](20261216_google-gemini-titanium.md)
- [MCPサーバーCVE波: mcp-atlassian 36件ほか](20261215_mcp-atlassian-cve-wave.md)
- [エージェント設定とスキルの供給網攻撃](20261217_agent-config-skill-supply-chain.md): 設定ファイルとスキル参照の信頼を悪用する攻撃。自動実行の既定無効化と参照固定が要る。
- [指示ファイルの宙吊り参照（Bloom）とJetBrains系CVE 2件](20261217_bloom-instructed-to-fail-jetbrains-cve.md)
- [LiteLLM: 任意の仮想キーからマスターキー窃取（GHSA-6g5v-v6mm-qqfv）](20261218_litellm-master-key-advisories.md)
- [MCP周辺CVE波（12-21）: Logfire形式文字列とAWS Serverless MCP](20261221_mcp-cve-logfire-aws.md)
- [Google DeepMind: リアルタイムセキュリティ監視](20261221_google-deepmind-security-oversight-agent.md): 決定論的コード中心＋選択的AIで攻撃成功をAI単独監視比1/4に（Google報告）。
- [ServiceNow AI Platform: サンドボックス脱出CVE-2026-138442がKEV入り](20261222_servicenow-ai-platform-kev.md)

- 2026-12-22、ServiceNow AI Platformの未認証サンドボックス脱出CVE-2026-138442がCISA KEV入り（期限12-25、トリアージ必須）。生成スクリプト実行基盤の封じ込め失敗は基盤全体の侵害になる（[ServiceNow KEV](20261222_servicenow-ai-platform-kev.md)、draft）。
- [MCP周辺CVE波（12-23〜24）: Google Agent Mesh、MongoDB MCP、mcporter等](20261224_mcp-cve-wave-dec23-24.md)
