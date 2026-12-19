---
type: Standard Note
title: "Agent Plugins v1.1.0作業ドラフト"
description: "スキルとMCPサーバーを1フォルダで配る包装標準に、ポータブルhooksが第三のコンポーネントとして追加された。"
tags: [agent-plugins, standard, skills, mcp]
status: deprecated
superseded_by: 20261216_agent-plugins-1-1.md
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: agent-plugins-v11
    resource: https://m.tomrochette.com/agents/skills/agent-plugins/
    title: "Agent Plugins (secondary)"
    author: Secondary summary
    last_modified: 2026-11-06
x-pola-category: agent-standardization
x-pola-published: 2026-11-06
x-pola-verification: secondary-only
---

# Overview
Agent Pluginsは `plugin.json`＋`skills/`＋`mcp.json` でスキルとMCPサーバーを包装する標準である。v1.0.0（2026年8月6日）は包装のみを定義し、配布・権限・マーケットプレイスは範囲外だった。v1.1.0作業ドラフトは2026年11月6日に開始した。

# Key findings
- 11月13日にポータブルhooks（`hooks.json`、コマンド封じ込めと承認ポリシー付き）が第三のコンポーネントとして追加された。
- 12月1日に発行者のプライバシー/利用規約URL、12月4日に拡張名前空間の緩和が入った。
- ホスト対応はCodexとCursorが文書化、Google Antigravityは11月25日に支援を発表、Claude Codeは自前形式のままである。

# Verification status
2026-12-16にv1.1が正式公開され、仕様原典を確認したため本ドラフト文書は廃止し、後継文書へ移行した。

# Implications for agent development
- スキルとMCPサーバーを1フォルダで配る包装は標準化が進むが、導入・更新・許可リストは依然クライアント任せである。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Interoperable Context](20261207_interoperable-context.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- Agent Plugins v1.1.0 working draft, started 2026-11-06 (secondary summary checked 2026-12-12).
