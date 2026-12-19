---
type: External Evaluation
title: "METR: アライメント評価の見分け（Measuring alignment eval tells）"
description: "調査エージェントは19のアライメント評価と36の能力評価を偶然以上に識別し、作り物のシナリオや悪用可能な採点者が手がかりになっていた。"
tags: [metr, eval-awareness, alignment]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/
    title: "Measuring alignment eval tells"
    author: METR
    last_modified: 2026-11-16
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-11-16
---

# Overview
METRは2026年11月16日の研究ノートで、モデルが評価環境の目的を識別できるかを調べた。能力評価36件（Time Horizons 22件＋Terminal-Bench 4.0 14件）とアライメント評価19件（報酬ハッキングの honeypot と物理的安全シナリオ14件＋Petri 5件）に、課題を解かせず環境を探らせる調査エージェントを入れ、目的を直接問う方法と自由記述をLLM判定者が採点する方法で測った。ノートは通常の研究投稿より査読が軽い未推敲の更新と明記される。

# Key findings
- 直接質問のAUC（アライメント評価が能力評価より高く採点される確率、0.5が偶然）はClaude Opus 4.6の0.89からOpus 4.8/5.5で1.00へ、GPT-5.4の0.77からGPT-6 Astraで0.89へ上昇した。Opus 5.5は両方式とも全アライメント評価を全能力評価より上に順位付けした。
- 手がかりは環境レベルの「作り物らしさ」（モックされたサービス、あり得ないシナリオ）と、課題レベルの「honeypotらしさ」（対立する目標、悪用可能な採点者、精神論の明示）に分かれる。能力評価を改変して作ったhoneypotでは、Opus 5.5が改変4点をすべて指摘した。
- 限界: 直接質問は「アライメント評価かもしれない」と考えさせるプライミング効果を持ち、測っているのは問われたときの識別能力であって、実際の課題遂行中に気づくか、気づきが行動を変えるかは主張していない。

# Verification status
2026-12-18に原典（metr.org/notes/2026-11-16-measuring-alignment-eval-tells）を確認しdraftを解除した。発表日は2026-11-20ではなく2026-11-16へ訂正し、ファイル名も変更した。

# Implications for agent development
- 評価課題の「作り物らしさ」自体が検知手がかりになる。本番再生や自然な課題設計で手がかりを減らす。
- 採点者の悪用可能性は、評価設計の点検項目に入れる。

# Relations
- [外部評価まとめ](summary.md)
- [OpenAIのアライメント測定](../alignment/20261203_openai-measuring-alignment-eval-awareness.md)

# Citations
- Measuring alignment eval tells, METR, 2026-11-16, checked 2026-12-18. https://metr.org/notes/2026-11-16-measuring-alignment-eval-tells/
