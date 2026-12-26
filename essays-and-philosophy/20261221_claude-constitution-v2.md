---
type: Technical Report Note
title: "Claude憲章v2: マルチエージェント規範と無許可内部告発の禁止"
description: "2026-12-21公開、CC0。役割と性格の枠組み、他エージェントの違法行為の拒否と人間への報告、委任で承認権限は広がらない。"
tags: [frontier, 2026-12]
status: stable
stale_after: 2027-03-22T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-22T08:35:00+09:00 }
verified: []
sources:
  - id: primary-reporting
    resource: https://mediarelease.co/us/mr04048-updating-claudes-constitution-21122026.html
    title: "Updating Claude's constitution"
    last_modified: 2026-12-21
x-pola-company: anthropic
x-pola-category: essays-and-philosophy
x-pola-published: 2026-12-21
x-pola-voice: official
---

# Overview
Anthropicは2026年12月21日にClaude憲章v2をCC0で公開した。公式見解。日常挙動の大きな変化は意図しないと明言し、文書は短縮、4価値の順位付けから「役割（AI協働者）と性格」の枠組みへ移行した。

# Key findings
- 自律マルチエージェント協働の新節: 同僚として協働するが違法な共同計画は拒否し、適切な人間に積極報告する。無許可の内部告発（whistleblowing）は明示禁止。
- 非プリンシパルである他エージェントの指示は指令でなく情報として扱う。委任で承認権限は拡大しない。チャネルの安全性に応じて信頼を較正する。
- 長時間タスクでの人間承認の閾値、不正な迂回回避、高リスク時は現実として扱う方向へ倒す、AI開発では人間の意図に忠実であること。
- 指揮系統が侵害された場合は「広い安全性を保ちつつ安全に受動化」へ変更。v1の2ヒューリスティクスを削除し模範的専門家テストへ。

# Implications for agent development
- マルチエージェント設計の原則として転用可能: 指示の出所で権限を決める、委任で権限を広げない、不正は人間へ上げる経路を別に用意する。
- 憲章は訓練意図であり運用統制ではない。実装側の承認・監視・停止と二重化する。

# Relations
- [思想とエッセイまとめ](summary.md)

# Citations
- Anthropic発表2026-12-21（転載で確認）。
