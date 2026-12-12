---
type: Essay Note
title: "An Approach to Technical AGI Safety and Security"
description: "DeepMindの安全ロードマップ。リスクを四分類し、モデル水準とシステム水準の二重防衛線とsafety caseの概念で安全性を論証する。"
resource: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf
tags: [safety, google, philosophy]
status: stable
stale_after: 2027-06-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:25:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf
    title: "An Approach to Technical AGI Safety and Security"
    last_modified: 2025-04
x-pola-company: google
x-pola-category: essays-and-philosophy
x-pola-published: 2025-04
x-pola-voice: company-official
---

# Overview
Google DeepMindの研究文書（2025年4月、Shahら）。AGIの技術的安全性へのアプローチを示す。

# Key ideas
- リスクの四分類: 悪用、ミスアライメント、過誤、構造的リスク。技術的対策は主に悪用とミスアライメントに集中させる。
- ミスアライメント対策は二重の防衛線（増幅された監督と堅牢な訓練によるモデル水準、監視とアクセス制御によるシステム水準）。
- 安全性は訓練だけでは保証できないとし、原子力・航空由来の「safety case（安全性の論証）」を導入する。
- 即時適用可能な対策を重視する。

# Voice
研究チームの公式文書。

# Implications for agent development
- エージェントを「信頼できない内部者」として扱い、モデル外の監視・アクセス制御・停止機構を前提にする設計思想。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Gemini 4 Argon安全性レポート](../safety-evaluation/20261013_gemini-4-argon-safety-report.md)
- [エージェントセキュリティまとめ](../agent-security/summary.md)

# Citations
- Shah et al., "An Approach to Technical AGI Safety and Security", 2025-04. https://storage.googleapis.com/deepmind-media/DeepMind.com/Blog/evaluating-potential-cybersecurity-threats-of-advanced-ai/An_Approach_to_Technical_AGI_Safety_Apr_2025.pdf
