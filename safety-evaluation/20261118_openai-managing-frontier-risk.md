---
type: Governance Note
title: "OpenAI: 学習から配備までのフロンティアリスク管理"
description: "OpenAIは保護4層とライフサイクル3段階を整理し、停止指示から最大35秒で出力を止めるControl Roomと、安全ケースに紐づくジョブIDによる推論制御を示した。"
tags: [governance, openai, containment]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://openai.com/index/managing-frontier-ai-risk/
  - id: primary-control-room
    resource: https://openai.com/index/control-room/
    title: "Control Room: A central system to track and stop model workloads"
    author: OpenAI
    last_modified: 2026-11-18
  - id: openai-managing-frontier-risk
    resource: https://openai.com/index/managing-frontier-ai-risk/
    title: "Managing frontier AI risk: From training to deployment"
    author: OpenAI
    last_modified: 2026-11-18
x-pola-company: openai
x-pola-category: safety-evaluation
x-pola-published: 2026-11-18
---

# Overview
OpenAIは2026年11月18日の「Managing frontier AI risk: From training to deployment」で、保護を4層（アライメント、セキュリティとサンドボックス、ブロック型セーフガード、監視と対応）、ライフサイクルを3段階（研究、内部配備、外部配備）に整理し、段階移行に安全レビューを必須化した。

# Key findings
- Control Roomは停止指示から最大35秒でモデル出力を停止し、推論層で強制する。Control Room自体が落ちた場合はフェイルクローズである。
- 研究ワークロードは承認済み安全ケースに紐づくジョブIDをControl Roomから取得し、推論エンジンが停止済みジョブへの要求を拒否する設計である（Control Room原典）。
- GPT-6.1 Astraを安全基準未達として保留したことが明言された。従業員は誰でもミスアライメント事案の公開を提起できる。

# Verification status
2026-12-17に原典確認済み。OpenAI公式記事とControl Room公式記事で、4層・3段階、35秒停止、フェイルクローズ、安全ケース紐づけ、GPT-6.1 Astra保留、従業員による公開提起を確認し、draftを解除した。

# Implications for agent development
- 停止機構はワークロード側でなく推論・実行基盤側に置き、フェイルクローズにするのが現在の到達点である。
- 段階ゲート（研究→内部→外部）の安全レビューは自社配備にも転用できる。

# Relations
- [安全性評価まとめ](summary.md)
- [学習環境の封じ込め](../agent-security/20261023_openai-training-environment-containment.md)

# Citations
- OpenAI, "Managing frontier AI risk: From training to deployment", 2026-11-18 (primary checked 2026-12-17); OpenAI, "Control Room" (primary checked 2026-12-17).
