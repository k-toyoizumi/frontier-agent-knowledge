# エージェントセキュリティ

同一性・認可、サンドボックスと封じ込め、入力検証、メモリ汚染対策、監視と停止など、エージェントを安全に動かすための境界設計に関する知識。

## Documents

- [summary](summary.md)
- [20261022_opensandbox-aaif](20261022_opensandbox-aaif.md)
- [20261023_openai-training-environment-containment](20261023_openai-training-environment-containment.md)
- [20261130_kimi-code-cve](20261130_kimi-code-cve.md)
- [20261201_ietf-mcp-security-considerations](20261201_ietf-mcp-security-considerations.md)
- [20261206_mcp-agent-identity-gap](20261206_mcp-agent-identity-gap.md)
- [20261212_agent-security-standards-landscape](20261212_agent-security-standards-landscape.md)

- [MCP CVE続報](20261209_mcp-cve-kong-circleci.md)

- [PostHog MCPサーバー侵害](20261211_posthog-mcp-attack.md)

- [zotero-mcp-server 0.18.1侵害：正規パイプライン経由のマルウェア](20261210_zotero-mcp-supply-chain.md)

- [Vite CVE-2026-140097悪用：AIコーディング認証情報が標的](20261214_vite-cve-agent-credentials.md)

## Reading order

1. `summary.md` で統合見解を読む。
2. 根拠が必要な場合は日付付き文書（`yyyymmdd_` 形式）へたどる。
3. `status: deprecated` や `stale_after` 経過の文書は現在の根拠にしない。
- [MCP認証欠陥CVE（draft）](20261215_mcp-cve-network-ai-miniorange.md)
- [Google: Gemini TitaniumとFairwind Beacon](20261216_google-gemini-titanium.md)
- [MCPサーバーCVE波: mcp-atlassian 36件ほか](20261215_mcp-atlassian-cve-wave.md)
- [エージェント設定とスキルの供給網攻撃（draft）](20261217_agent-config-skill-supply-chain.md)
- [指示ファイルの宙吊り参照（Bloom）とJetBrains系CVE 2件](20261217_bloom-instructed-to-fail-jetbrains-cve.md)
- [Anthropic FlashProve更新](20261217_anthropic-flashprove-update.md)
- [LiteLLM: 任意の仮想キーからマスターキー窃取（GHSA-6g5v-v6mm-qqfv）](20261218_litellm-master-key-advisories.md)
- [MCP周辺CVE波（12-21）: Logfire形式文字列とAWS Serverless MCP](20261221_mcp-cve-logfire-aws.md)
- [Google DeepMind: リアルタイムセキュリティ監視](20261221_google-deepmind-security-oversight-agent.md)
- [ServiceNow AI Platform: サンドボックス脱出CVE-2026-138442がKEV入り](20261222_servicenow-ai-platform-kev.md)
- [MCP周辺CVE波（12-23〜24）: Google Agent Mesh、MongoDB MCP、mcporter等](20261224_mcp-cve-wave-dec23-24.md)
