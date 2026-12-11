---
type: Playbook
title: "アライメント評価チェックリスト"
description: "評価意識と環境の現実味を点検し、本番挙動に近いアライメント測定を行うための確認項目。"
tags: [alignment, evaluation, checklist, playbook]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "../external-evaluation/20261120_metr-alignment-evaluation-discrimination.md"
  - resource: "../external-evaluation/20261209_apollo-scheming-assessments.md"
  - resource: "../safety-evaluation/20261210_anthropic-model-7-risk-update.md"
x-pola-category: dev-environment
x-pola-published: 2026-12-12
---

# Overview
OpenAIとAnthropicのアライメント測定研究に基づく、エージェント評価の設計チェックリストである。

# Checklist
- [ ] 静的テスト、本番に近い再生（deployment simulation）、敵対的監査の3層がある。
- [ ] 評価課題に、モデルが試験だと気づける合成的な手がかり（不自然なツール応答、作り物の障害、露骨な採点条件）が残っていないか点検した。
- [ ] 評価意識そのものを測り、スコアと併記している。
- [ ] 評価目的を名指しした場合としない場合で結果が変わるかを測り、目的推測への敏感さを把握している。
- [ ] 監視はCoTだけに依存せず、ツール呼び出しと成果物の検証を含む。監視回避の評価条件を明記している。
- [ ] 停止機構と資格情報がエージェントの書き込み範囲外にあり、実行前ブロックの迂回試行まで測っている。
- [ ] 自己評価と独立評価を区別し、評価環境の現実味の限界を報告に書いている。

- [ ] 既知の模擬違反を検出でき、通常の対照例を通せた。見逃し・誤検知・中断を別集計し、分母と試行数を記録した。
- [ ] 同じモデル版、課題、予算で指示・ツール変更前後を比較し、外部送信と長期保存の拒否をログで確認した。保護試験の失敗時は配備を中止した。

# Relations
- [開発環境への適用まとめ](summary.md)
- [OpenAIのアライメント測定](../alignment/20261203_openai-measuring-alignment-eval-awareness.md)
- [DeepSeek V4 Proの第三者評価](../safety-evaluation/20261125_deepseek-v4-pro-concordia-audit.md)
