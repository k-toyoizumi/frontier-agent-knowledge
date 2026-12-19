---
type: Standardization Guidance
title: "AAIF: 標準が成熟するまでの橋としてのAgent Skills"
description: "AAIF公式ブログ。スキルは手順を教えるが強制しない。同一性・署名・同意・競合解決は仕様外で、認可層が担う。"
tags: [aaif, agent-skills, mcp, a2a, authorization]
status: stable
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: aaif
    resource: https://aaif.io/blog/agent-skills-as-a-bridge-we-can-ship-while-agent-standards-mature
    title: "Agent Skills as a bridge we can ship while agent standards mature"
    last_modified: 2026-12-16
x-pola-company: aaif
x-pola-category: agent-standardization
x-pola-published: 2026-12-16
---

# Overview
Agentic AI Foundation公式ブログ（2026年12月16日）。仕様変更ではなく運用ガイダンス。MCPは能力接続、A2Aはエージェント間連携、Agent Skillsは手順、AGENTS.mdはプロジェクト文脈という層分けを再確認し、委任・同意・認可など未標準化部分をスキルで橋渡しする考え方を示す。

# Key findings
- スキルは指示するが強制しない。強制は認可サーバー、リソースサーバー、ゲートウェイの仕事。
- 4つの境界: スキル自体に発行者同一性・署名・来歴がない。allowed-toolsは事前承認であって認可ではない。指示は同意ではない（同意は独立に取得）。ポリシースキル同士の競合に優先順位の定義がない。
- 実務指針: 判断はSKILL.md、機構と資格情報処理はscripts/へ。スキルはコードとして版管理・レビュー・固定し、発火と遵守をテストし、橋渡しスキルには引退条件（置き換える仕様能力）を書く。
- SCIMによるエージェント登録の例: 対応しないサーバーでは「利用者として静かに登録せず停止して報告」という組織判断をスキルに記録する。

# Implications for agent development
- 自前スキルの棚卸し観点がそのまま使える: 署名なし前提のレビュー、allowed-toolsの誤解防止、同意の独立取得、引退条件。
- metadataの再出キーは将来仕様化の証拠になる。名前空間付きで記録する。

# Relations
- [エージェント標準化まとめ](summary.md)

# Citations
- AAIF, "Agent Skills as a bridge we can ship while agent standards mature", 2026-12-16. https://aaif.io/blog/agent-skills-as-a-bridge-we-can-ship-while-agent-standards-mature
