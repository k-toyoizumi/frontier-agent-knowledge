---
type: Essay Note
title: "Qwen3-Coder-Next（検証しやすさの設計）"
description: "Qwenのコーディングエージェント論。「解くのは難しく、検証は易しい」という原則で訓練をスケールさせ、検証可能な環境構築をエージェント訓練の核心とする。"
resource: https://github.com/QwenLM/Qwen3-Coder/raw/refs/heads/main/qwen3_coder_next_tech_report.pdf
tags: [agentic-coding, qwen, verification]
status: stable
stale_after: 2027-06-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:25:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://github.com/QwenLM/Qwen3-Coder/raw/refs/heads/main/qwen3_coder_next_tech_report.pdf
    title: "Qwen3-Coder-Next（検証しやすさの設計）"
    last_modified: 2026-02-03
x-pola-company: qwen
x-pola-category: essays-and-philosophy
x-pola-published: 2026-02-03
x-pola-voice: company-official
---

# Overview
Qwen Teamの技術レポート（2026年2月3日）とQwen3-Coder発表（2025年7月）の思想的 framing。

# Key ideas
- コーディングモデルを「コードを書く助手」ではなく、リポジトリを理解し計画・テスト・修正を反復する「実践的な協働者」として位置づける。
- 訓練は「解くのは難しく、検証は易しい（Hard to Solve, Easy to Verify）」という原則でスケールさせる。
- 検証可能な実行可能タスクの大規模合成と再現可能な環境構築が「エージェント訓練の核心」である。

# Voice
会社公式の技術レポート。

# Implications for agent development
- 「検証しやすさを設計する」ことがエージェント訓練の成否を分けるという主張は、評価と報酬の設計の直接の指針になる。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Agentic Thinking](20260326_lin-agentic-thinking.md)
- [METR時間地平線](20250319_metr-time-horizons-philosophy.md)

# Citations
- Qwen Team, "Qwen3-Coder-Next Technical Report", 2026-02-03. https://github.com/QwenLM/Qwen3-Coder/raw/refs/heads/main/qwen3_coder_next_tech_report.pdf
