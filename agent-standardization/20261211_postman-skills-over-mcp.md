---
type: Standard Note
title: "PostmanがSkills over MCP対応を出荷"
description: "SEP-2640対応を実装し、SHA-256マニフェスト検証を表示。仕様変更ではなく第三者クライアントの実装進展。"
tags: [mcp, skills, postman, implementation]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: postman
    resource: https://blog.postman.com/whats-new-in-postman-skills-over-mcp-monitors-oauth-2-0/
    title: "What's new in Postman: Skills over MCP"
    author: Postman
    last_modified: 2026-12-11
x-pola-company: external
x-pola-category: agent-standardization
x-pola-published: 2026-12-11
---

# Overview
Postmanは2026年12月11日、Postman 12.40.3とCLI v1.98.0でSkills over MCP（SEP-2640）の閲覧・取得・検証に対応した。これは仕様変更ではなく実装の進展である。Anthropicの先行実装（2026年11月24日ベータ、既報）に続き、主要ツールが実装する段階への移行を示す。対象7社ホスト全体の対応表は未確認である。

# Key findings
- 取得したスキルはサーバーのマニフェスト（各ファイルのサイズとSHA-256）と照合され、一致が表示される。CLIは検証を通ったファイルだけを表示する。
- 外部由来スキルの信頼境界（ハッシュ検証、承認、権限範囲）を実装で示した例である。

# Verification status
原典ブログを2026-12-12に確認した。MCP Extension Support Matrixの行単位確認は未実施のため、個別ホスト対応は未確認とする。

# Implications for agent development
- スキル取得時はマニフェストのハッシュ照合を必須にし、検証を通らないファイルは読み込まない。仕様の存在と実装対応を分けて記録する。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [Skills over MCP実装状況](20261207_skills-over-mcp-implementation-status.md)

# Citations
- Postman, "What's new in Postman: Skills over MCP", 2026-12-11. https://blog.postman.com/whats-new-in-postman-skills-over-mcp-monitors-oauth-2-0/
