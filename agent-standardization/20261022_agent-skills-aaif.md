---
type: Standard Note
title: "Agent Skills（SKILL.md）とAAIFへの寄贈"
description: "Agent SkillsはSKILL.mdを核とする再利用可能な手順の形式で、2026年10月22日にAgentic AI Foundationへ寄贈された。"
resource: https://agentskills.io
tags: [skills, skill-md, aaif, standard]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: agent-skills-spec
    resource: https://agentskills.io
    title: "Agent Skills specification"
    author: Agentic AI Foundation
    last_modified: 2026-10-22
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-10-22
---

# Overview
Agent Skillsは、フォルダ内の `SKILL.md`（YAMLフロントマターのname/description＋Markdown手順）と、任意のscripts/references/assetsで構成される、エージェント向けの再利用可能な手順のオープン形式である。

# Key findings
- 必須フィールドは `name`（1〜64文字、小文字・数字・ハイフン、フォルダ名と一致）と `description`（1〜1,024文字、何をするかといつ使うか）である。任意フィールドにlicense、compatibility、metadata、allowed-tools（実験的）がある。
- 読み込みはprogressive disclosureの3段階である。起動時は名前と説明（約100トークン）、発動時にSKILL.md本文（5,000トークン・500行未満推奨）、必要時に参照ファイルを読む。
- descriptionがスキルの発動を決めるため、「何をするか」と「いつ使うか」の両方を書く必要がある。
- 2026年10月22日にAnthropicがAgent SkillsをAAIFへ寄贈し、名称・ロゴ・GitHub組織・ドメインが財団へ移った。寄贈時点で70超のエージェントプラットフォームが統合していたとされる。
- スキルはプログラムではなく指示である。モデルは手順を省略・並べ替え・誤適用しうるため、検証と承認の設計が別途必要である。

# Implications for agent development
- スキル本文は短く保ち、詳細は1階層の参照ファイルへ分ける。長い参照には目次を付ける。
- allowed-toolsのような権限の事前承認はホストごとに支援が異なるため、移植性を前提にしない。
- スキルの配布と更新では、内容のハッシュと承認の失効を扱う。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [スキル作成チェックリスト](../dev-environment/20261212_skill-authoring-checklist.md)

# Citations
- Agent Skills specification, agentskills.io; AAIF donation announcement, 2026-10-22.
