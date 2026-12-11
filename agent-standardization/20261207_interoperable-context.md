---
type: Standard Note
title: "Interoperable Context: 文脈の移植性への約束"
description: "OpenAI、Microsoft、NVIDIA、Notionが、スキルや指示を製品間で移せる標準を広げる約束を発表したが、新仕様と日程はまだない。"
tags: [interoperability, openai, standard]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: interoperable-context
    resource: https://interoperable-context.org
    title: "Interoperable Context letter"
    author: OpenAI, Microsoft, NVIDIA, Notion
    last_modified: 2026-12-07
x-pola-company: openai
x-pola-category: agent-standardization
x-pola-published: 2026-12-07
---

# Overview
2026年12月7日にOpenAI、Microsoft、NVIDIA、Notionが「Interoperable Context」の共同書簡を発表した。知識ベース、スキル、プラグイン、指示、文書を異なるエージェント間で再利用できる標準を広げるという約束である。

# Key findings
- 土台としてMCP、AGENTS.md、Agent Skills、Agent Pluginsが挙げられた。「既存の標準は採用・拡張し、ないものは一緒に作る」という方針である。
- 新しい仕様、リリース日、製品変更は名指しされていない。現時点では方向性の宣言である。
- 会話履歴、メモリ、パーソナライズ、専有のシステム情報は私的なまま残ってよいと線引きされている。対象はエージェントが使う作業ファイルであり、個人の蓄積データではない。

# Implications for agent development
- 指示・スキル・知識は、特定製品に閉じない形式（AGENTS.md、SKILL.md、MCP）で保持すると移行コストが下がる。
- メモリや履歴の移植性は約束の対象外であるため、長期記憶は自前で形式と保存先を持つ設計が引き続き必要である。

# Relations
- [エージェント標準化まとめ](summary.md)
- [AGENTS.md](20251209_agents-md-aaif.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- Interoperable Context letter, 2026-12-07.
