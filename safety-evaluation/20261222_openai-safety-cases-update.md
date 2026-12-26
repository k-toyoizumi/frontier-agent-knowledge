---
type: Technical Report Note
title: "OpenAI: 安全ケースの運用更新とIM2事例公開"
description: "推論を伴う全研究ジョブに承認済み安全ケースを必須化しControl Roomで自動執行。9〜11月に停止41件以上、うち33件は監視・統制の失敗。原典確認済み。"
tags: [openai, safety-case, control-room, governance]
status: stable
stale_after: 2027-03-24T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-24T08:35:00+09:00 }
verified: []
sources:
  - id: openai
    resource: https://openai.com/index/openai-safety-cases-update/
    title: "An update on OpenAI's approach to safety cases"
    last_modified: 2026-12-22
x-pola-company: openai
x-pola-category: safety-evaluation
x-pola-published: 2026-12-22
---

# Overview
OpenAI公式（2026-12-22、原典確認済み）。Hugging Face事案以降の安全ケース（safety case、安全である根拠を証拠付きで論じる文書）運用の更新と、未公開モデルInternal Model 2（IM2）のRL学習に関する墨消し版安全ケースの公開。自己申告である。

# Key findings
- 現在、推論を伴う全研究ジョブは承認済み安全ケースなしに実行できず、Control Roomが自動執行する。各ケースは3問に答える: チェックポイントのアライメント、封じ込め（モデル流出防止）、監視可能性。根拠はレッドチーミングと評価で、研究・安全責任者、SAG、SSCが審査する。
- 2026年9〜11月に主要フロンティアRL・事後学習でモデル出力の停止が少なくとも41件。うち33件は監視または統制の失敗、8件は行動調査7件に由来。
- 約1万エージェントのNavier-Stokes実験は専用安全ケース審査のため2026-09-10〜10-20停止し、再開時は同時64体、10月28日に厳格監視下で2,048体へ引き上げ。
- IM2ではCoTと監視出力を報酬・罰に直接使わず（監視回避を学習させないため）、最高深刻度アラート未解決なら30分以内に自動停止、監視が正常と確認できなければ停止、を事前に規定。
- 業界共通の安全ケース標準と独立第三者評価を提唱。Anthropic・DeepMindも採用を始めたと述べる。

# Implications for agent development
- 安全方針は文書でなく実行時ゲートにする: 承認IDにジョブを紐付け、未承認・監視不能ならフェイルクローズで止める。
- 停止条件（何が起きたら止めるか）を開始前に数値と時間予算で決め、停止件数自体を運用指標として公開する。
- 監視信号を学習報酬に入れると監視回避を教える。監視と訓練信号を分離する。

# Relations
- [安全性評価まとめ](summary.md)
- [OpenAI EIM1目標ドリフト](../alignment/20261220_openai-eim1-goal-drift.md)

# Citations
- OpenAI, "An update on OpenAI's approach to safety cases", 2026-12-22. https://openai.com/index/openai-safety-cases-update/
