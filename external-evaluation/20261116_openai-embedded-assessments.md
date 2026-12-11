---
type: External Evaluation
title: "OpenAI embedded assessments: 外部専門家の内部アクセス評価"
description: "OpenAIはApollo、METR等へ内部モデルへの深いアクセスを与える評価を開始したが、情報留保と公表証拠の制限が独立性の条件になる。"
tags: [external-evaluation, openai, apollo, metr]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: openai-embedded-assessments
    resource: https://postcutoff.com/e/2026-11-16-openai-embedded-assessments-apollo-metr-transluce-goodfire/
    title: "OpenAI embedded assessments (secondary)"
    author: Secondary summary
    last_modified: 2026-11-16
x-pola-company: openai
x-pola-category: external-evaluation
x-pola-published: 2026-11-16
x-pola-verification: secondary-only
---

# Overview
OpenAIは2026年11月16日に、Apollo Research、METR、Transluce、Goodfireと共同で、外部専門家に内部モデルとシステムへの深いアクセスを与え、アライメント調査と安全策試験を行うembedded assessmentsの第一段階を開始した。

# Key findings
- Apolloは学習コード、データセット、推論トレース付きRLロールアウト、中間チェックポイントへアクセスする（有償）。ただしOpenAIは技術的不可能性・安全・IPを理由に情報留保が可能で、公表できる裏付け証拠には制限がある。
- METRは最大RL実行のアライメント評価を無償で実施し、報告を公表予定である。安全・セキュリティ委員会が未編集報告を受ける。
- 対照として、Anthropicは10月にMETR評価者6名へ従業員並みアクセスと拒否権なし公表権を与えたとされる。

# Verification status
OpenAI発表の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 外部評価の独立性は「アクセス範囲」と「公表権」の条件で大きく変わる。評価結果を読むときはこの2条件を確認する。

# Relations
- [外部評価まとめ](summary.md)
- [Apollo scheming assessments](20261209_apollo-scheming-assessments.md)

# Citations
- OpenAI embedded assessments announcement, 2026-11-16 (secondary summary checked 2026-12-12).
