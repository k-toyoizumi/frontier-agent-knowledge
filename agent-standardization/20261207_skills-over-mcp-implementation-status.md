---
type: Standard Note
title: "Skills over MCPのホスト実装状況"
description: "SEP-2640はFinalだが仕様はBeta段階で、クライアント対応は22中10、ChatGPTは部分対応、CursorとClaude Desktopは未対応である。"
tags: [mcp, skills, standard]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://github.com/modelcontextprotocol/ext-skills/blob/main/docs/implementations.md
    title: "ext-skills implementations list"
    author: Model Context Protocol project
    last_modified: 2026-12-07
  - id: primary-overview
    resource: https://modelcontextprotocol.info/extensions/skills/overview/
    title: "Skills extension overview (SEP-2640 Final)"
    author: Model Context Protocol project
    last_modified: 2026-12-07
  - id: skills-over-mcp-status
    resource: https://naditu.com/blog/mcp-skills-extension-manifests-security-and-client-support
    title: "Skills over MCP status (secondary)"
    author: Secondary summary
    last_modified: 2026-12-07
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-12-07
---

# Overview
2026年12月1〜7日時点のSkills over MCP（SEP-2640）の実装状況を整理する。SEPはFinalだが、ext-skills v0.1.0仕様はBeta段階で破壊的変更がありうる。

# Key findings
- SDK対応はTypeScript 2.4.0、C# 2.4.0、Rust rmcp 3.9.0、Ruby 1.9.0、FastMCP 4.2.0。Pythonはマージ済み未リリースである。
- クライアント対応は22中10。Claude（Web/Code）、VS Code Copilot（1.147以降、サーバーごとに同意）、Glean、OpenCode等が対応する。ChatGPT/Codexは公式実装一覧で `planned`（11月にプラグイン提出時のスキル取り込みが差し戻され、ChatGPTとCodex双方の対応まで保留）。CursorとClaude Desktopは公式ホスト一覧に掲載がない。クライアント対応22中10という数値は公式クライアントマトリクスの二次集計（2026-12-05時点）による。
- `resources/read` でSKILL.mdを読むだけではスキルは発動しない、という境界が明記された。

# Verification status
2026-12-17に原典確認済み。MCP公式のext-skills実装一覧と拡張概要で、SEP-2640 Final・仕様Beta、SDK各版、Python未リリース、主要ホストの状態、`resources/read`だけでは発動しない境界を確認し、draftを解除した。22中10の数値のみ公式マトリクスの二次集計に依存する。

# Implications for agent development
- 当面はローカルSKILL.md配布とSkills over MCPの二重対応が現実的である。
- サーバーごとの同意とバージョン別承認が、外部指示の信頼境界の実装例になる。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- MCP ext-skills SEP-2640 implementation status, 2026-12-07 (primary implementations list checked 2026-12-17).
