# エージェントセキュリティ

同一性・認可、サンドボックスと封じ込め、入力検証、メモリ汚染対策、監視と停止など、エージェントを安全に動かすための境界設計に関する知識。

## Documents

- [統合まとめ](summary.md) — 目的と現時点の判断
- [OpenSandbox: AAIF加入のサンドボックス基盤](20261022_opensandbox-aaif.md) — OpenSandboxは外向き通信の資格情報を管理するvaultを文書化している。
- [20261023_openai-training-environment-containment](20261023_openai-training-environment-containment.md)
- [Kimi Codeの認可問題 CVE-2026-139889](20261130_kimi-code-cve.md) — CVE-2026-139889はKimi Codeのツール認可に関する報告。
- [20261201_ietf-mcp-security-considerations](20261201_ietf-mcp-security-considerations.md)
- [MCPのエージェント同一性ギャップ](20261206_mcp-agent-identity-gap.md) — MCP認可拡張には非対話の機械間認証と企業管理の認可がある。
- [OWASP ASI06とメモリ汚染](20261212_agent-security-standards-landscape.md) — draft。OWASP ASI06はメモリと文脈の汚染を独立したリスクとして扱う。

## Reading order

1. `summary.md` で統合見解を読む。
2. 根拠が必要な場合は日付付き文書（`yyyymmdd_` 形式）へたどる。
3. `status: deprecated` や `stale_after` 経過の文書は現在の根拠にしない。
