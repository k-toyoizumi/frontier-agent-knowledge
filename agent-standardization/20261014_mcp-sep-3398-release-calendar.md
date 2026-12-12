---
type: Standard Note
title: "MCP SEP-3398: 仕様リリースのカレンダー化"
description: "MCP仕様リリースは3月・9月の最終火曜の8か月周期となり、次回は2027年3月30日へ移動したため、2026-07-28版が当面の安定版である。"
tags: [mcp, standard, release]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: mcp-sep-3398
    resource: https://modelcontextprotocol.io/seps/3398-release-cycle-updates
    title: "SEP-3398 Release Cycle Updates"
    author: MCP Project
    last_modified: 2026-10-14
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-10-14
x-pola-verification: primary-verified-2026-12-12
---

# Overview
MCPプロジェクトは2026年10月14日にSEP-3398を採択し、仕様リリースをカレンダー化した。

# Key findings
- 仕様リリースは3月・9月の最終火曜、8か月周期である。ソフトフリーズ2.5か月前、SDKベータ1.5か月前、ハードフリーズ1か月前と定められた。
- 2026年12月予定だった次回リリースは2027年3月30日へ移動した。ソフトフリーズ2027年1月15日、SDKベータ2027年2月13日、ハードフリーズ2027年2月28日。SEP-3398はAccepted（2026年10月14日）であり、プロセス変更でプロトコルのメッセージやスキーマは変えない。

# Verification status
原典SEPとMCPブログ、投票サイトのカレンダーを2026-12-12に確認し完全一致を確認した。

# Implications for agent development
- 2026-07-28版が当面の安定版であり、移行計画は2027年3月版を節目に組める。

# Relations
- [エージェント標準化まとめ](summary.md)
- [MCP仕様 2026-07-28](20260728_mcp-specification-stateless.md)

# Citations
- MCP SEP-3398, Accepted 2026-10-14. https://modelcontextprotocol.io/seps/3398-release-cycle-updates
