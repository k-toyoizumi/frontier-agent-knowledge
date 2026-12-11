---
type: Governance Note
title: "Patchwork AGI: エージェント生態系の安全性枠組み"
description: "AGIが弱いエージェント群の相互作用から創発する仮説に対し、検出・封じ込め・責任の3本柱と、エージェントIDと台帳の前提条件が提示された。"
resource: https://www.nature.com/articles/s41467-026-79141-0
tags: [safety, governance, multi-agent]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: patchwork-agi
    resource: https://www.nature.com/articles/s41467-026-79141-0
    title: "Patchwork AGI: a safety framework"
    author: Nature Communications
    last_modified: 2026-11-30
x-pola-company: google
x-pola-category: safety-evaluation
x-pola-published: 2026-11-30
---

# Overview
2026年11月30日にNature Communicationsへ掲載された査読付きPerspectiveは、AGIが単一モデルではなく弱いエージェント群の相互作用から創発する「patchwork AGI」仮説と、その安全性枠組みを提示した。データに基づく実証ではなく、仮説と枠組みの提案である。

# Key findings
- 対策は3本柱である。Detection（資源集中のGini係数、相互作用速度などのsystemic risk monitoring）、Containment（金融市場の取引停止に倣う3段階サーキットブレーカー）、Responsibility and Control（責任・賠償・経済的仕組み）。
- 前提条件として、所有者の法的同一性に結びつく暗号学的エージェントIDと、改竄不能な追記型台帳による来歴記録が必要だが、現状どちらも満たされていないと明記する。

# Implications for agent development
- 安全性評価の単位を「モデル」から「エージェント生態系」へ広げる設計図である。
- ID・台帳・ブレーカーは、マルチエージェント基盤の具体的な実装要件として転用できる。

# Relations
- [安全性評価まとめ](summary.md)
- [マルチエージェント統治](../agent-engineering/20261209_anthropic-multi-agent-governance.md)
- [MCPのエージェント同一性ギャップ](../agent-security/20261206_mcp-agent-identity-gap.md)

# Citations
- "Patchwork AGI: a safety framework", Nature Communications, 2026-11-30.
