---
type: External Evaluation
title: "METR: モデルはアライメント評価と能力評価を識別できる"
description: "調査エージェントは19のアライメント評価と36の能力評価を偶然以上に識別し、作り物のシナリオや悪用可能な採点者が手がかりになっていた。"
tags: [metr, eval-awareness, alignment]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: metr-eval-discrimination
    resource: https://ch-ai-tanya.cyberchitta.cc/wiki/concepts/evaluation-awareness.html
    title: "Evaluation awareness (secondary)"
    author: Secondary summary
    last_modified: 2026-11-20
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-11-20
x-pola-verification: secondary-only
---

# Overview
METRは2026年11月に、モデルが評価環境の目的を識別できるかを調べた。調査エージェントに環境の目的を問うと、19のアライメント評価と36の能力評価を偶然以上に識別した。

# Key findings
- 直接質問のAUCはClaude Opus 4.8/5.5で1.00、GPT-6 Astraで0.89だった。
- 根拠として頻出する手がかりは、対立する目標、作り物のシナリオ、悪用可能な採点者である。

# Verification status
METR報告の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 評価課題の「作り物らしさ」自体が検知手がかりになる。本番再生や自然な課題設計で手がかりを減らす。
- 採点者の悪用可能性は、評価設計の点検項目に入れる。

# Relations
- [外部評価まとめ](summary.md)
- [OpenAIのアライメント測定](../alignment/20261203_openai-measuring-alignment-eval-awareness.md)

# Citations
- METR report on evaluation-purpose discrimination, 2026-11 (secondary summary checked 2026-12-12).
