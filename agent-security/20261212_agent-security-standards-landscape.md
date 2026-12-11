---
type: Security Note
title: "エージェントセキュリティ標準の現在地（OWASP / MITRE / NIST）"
description: "OWASPは永続メモリ汚染と自律ツール実行の複合を主眼に置き、防御はモデル外の最小権限、短期資格情報、egress遮断、人間承認に置くのが現在の合意である。"
tags: [security, owasp, mitre, nist, prompt-injection]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: agent-security-standards
    resource: https://aisuperior.com/blog/ai-agent-security/
    title: "AI agent security standards (secondary)"
    author: Secondary summary
    last_modified: 2026-12-12
x-pola-category: agent-security
x-pola-published: 2026-12-12
x-pola-verification: secondary-only
---

# Overview
2026年後半のエージェントセキュリティ標準の動向を整理する。OWASP GenAI Security Project、MITRE ATLAS、NIST CAISIが主な担い手である。

# Key findings
- OWASP LLM Top 10 2026でExcessive Agencyが6位から3位へ上昇した。12月更新のLLM01は、単発のプロンプト注入より「永続メモリ汚染＋自律ツール実行」の複合を主眼に置く。
- Agentic Top 10（ASI01 Goal Hijack〜ASI10 Rogue Agents）は、プロンプト注入に確実な防止策はないと明記する。
- MITRE ATLAS 2026.10（10月28日）がレッドチーム用テクニックIDを追加した。NIST CAISIのエージェント標準イニシアチブは8月14日更新時点で最終指針なし。
- 適応的攻撃の研究では、公表済み防御12件の多くが90%超の成功率で突破された。

# Verification status
各文書の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 防御はモデル外に置く。最小権限、短期資格情報、egress遮断、不可逆操作への人間承認、サンドボックスが現在の合意である。
- メモリ書き込みゲート（何を長期記憶へ書いてよいかの審査）が新しい必須統制になる。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [IETF MCPセキュリティ考慮事項](20261201_ietf-mcp-security-considerations.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- OWASP LLM Top 10 2026 / Agentic Top 10; MITRE ATLAS 2026.10; NIST CAISI agent standards initiative (secondary summary checked 2026-12-12).
