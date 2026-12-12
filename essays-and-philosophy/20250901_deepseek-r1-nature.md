---
type: Essay Note
title: "DeepSeek-R1（Nature論文）の思想"
description: "R1論文が提示する「推論は教えるものではなくインセンティブで引き出すもの」という見方。純粋RLによる推論の自己進化を報告する。"
resource: https://www.nature.com/articles/s41586-025-09422-z
tags: [reasoning, deepseek, rl]
status: stable
stale_after: 2027-06-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:25:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://www.nature.com/articles/s41586-025-09422-z
    title: "DeepSeek-R1（Nature論文）の思想"
    last_modified: 2025-09
x-pola-company: deepseek
x-pola-category: essays-and-philosophy
x-pola-published: 2025-09
x-pola-voice: company-official
---

# Overview
DeepSeek-AIの査読論文（arXiv 2025年1月、Nature 645, 633–638、2025年9月）。技術論文だが思想的含意が強いため本カテゴリにも収録する。

# Key ideas
- 人間が定義した推論パターンはモデルの探索を制限しうる。
- SFTを経ずに純粋なRL（GRPO、最終答えの正誤のみの報酬）で推論を「自己進化」させたR1-Zeroは、検証・反省・代替案探索を自発的に獲得し、「aha moment」と呼ばれる自己修正行動が出現した。
- 「推論は教えるものではなく、インセンティブで引き出すもの」。

# Voice
会社公式の研究論文。

# Implications for agent development
- エージェント訓練でも「手順の模倣（SFT）」より「結果への報酬と自由な探索」が新しい行動を生む可能性を示す。
- 同時に、報酬設計が行動の質を決めるという警告でもある。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Self-Credit](../models-and-training/20261020_self-credit-agentic-rl.md)

# Citations
- DeepSeek-AI, "DeepSeek-R1 incentivizes reasoning in LLMs through reinforcement learning", Nature, 2025. https://www.nature.com/articles/s41586-025-09422-z
