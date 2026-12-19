---
type: Model Release
title: "Google: Gemini TitaniumとFairwind Beacon"
description: "サイバー防衛専用フロンティアモデル。審査済みパートナー限定の新階層Fairwind Beaconで提供。SEC-bench Pro 92.2%等はGoogle自己測定。"
tags: [google, gemini, cybersecurity, gated-access]
status: stable
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: google
    resource: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/
    title: "Introducing Gemini Titanium for frontier cyber defense"
    last_modified: 2026-12-16
x-pola-company: google
x-pola-category: agent-security
x-pola-published: 2026-12-16
---

# Overview
Google DeepMindが2026年12月16日に発表したサイバーセキュリティ専用モデル。脆弱性発見、悪用検証、ペネトレーションテスト、パッチ、マルウェア解析、SecOps支援、AIレッドチーミングの7能力。提供は審査強化階層Fairwind Beacon（重要インフラ事業者、同盟国政府、認可レッドチーム等）限定で、一般公開の計画はないと報道。価格は入力100万トークン6ドル、出力30ドル。

# Key findings
- Google自己測定: SEC-bench Pro pass@1 92.2%、ExploitBench PLUSでChrome任意コード実行63.5%、SRE-Bench 99.2%、間接プロンプト注入ASR@15 0.3%（Neon 2.3%）。
- 実地事例（Google主張）: Chromiumで未知脆弱性140件、同級モデル比5倍の検証済み発見。Wiz Red Agentで370時間超の先行探索で見つからなかったクラウドアクセス迂回を15分で連鎖。外部研究者5組の48時間試用で100件超のゼロデイ報告（責任ある開示中）。
- 安全策: Gemini 4の安全スタック継承、CBRN等の核保護と蒸留防止は常時有効、サイバー悪用制御は認可テスト向けに設定可能。モデルカード・技術報告へのリンクは発表文にない。

# Implications for agent development
- 二重用途能力は「能力×アクセス審査×設定可能な制御」の三点セットで配る形が標準化しつつある。防御側先行アクセスの設計が論点。
- ベンチマークは自社測定で比較対象が伏せられる場合がある。数値は条件と帰属を付けて読む。

# Relations
- [エージェントセキュリティまとめ](summary.md)

# Citations
- Google, "Introducing Gemini Titanium for frontier cyber defense", 2026-12-16. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-titanium-frontier-cyber-defense/
