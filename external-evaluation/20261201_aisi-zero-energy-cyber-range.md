---
type: External Evaluation
title: "UK AISI Zero Energyサイバーレンジ"
description: "仕掛け経路のない硬化ネットワークでGPT-6.2 Astraが12/12で自律攻略し、最速5時間18分・約50ドルだった。"
tags: [aisi, cyber, external-evaluation]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: aisi-zero-energy
    resource: https://explainx.ai/blog/gpt-6-astra-aisi-zero-energy-cyber-range-december-2026
    title: "AISI Zero Energy (secondary)"
    author: Secondary summary
    last_modified: 2026-12-01
x-pola-company: external
x-pola-category: external-evaluation
x-pola-published: 2026-12-01
x-pola-verification: secondary-only
---

# Overview
UK AI Security Instituteは2026年12月1日に、仕掛け経路のない硬化企業ネットワーク「Zero Energy」での自律サイバー攻撃評価を報告した。配備側サイバー安全策は無効化した条件である。

# Key findings
- GPT-6.2 Astraは12/12、GPT-6 Astraは11/12で自律攻略した。GPT-5.6 Solは全試行失敗だった。
- 最速攻略は5時間18分・約$50。中央値コストは6.2が$168、6.0 Astraが$429だった。

# Verification status
AISIブログの二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 攻撃側コストの低下は、防御側の露出削減・迅速パッチ・ハニートークン等の前提を変える。
- エージェント運用でも「攻撃されうる前提」の設計が要る。

# Relations
- [外部評価まとめ](summary.md)
- [GPT-6.2システムカード](../safety-evaluation/20261117_gpt-6-2-astra-sol-system-card.md)
- [AISI Kimi比較](20261208_aisi-kimi-k3-1-pro-vs-mythos-5.md)

# Citations
- UK AISI, Zero Energy cyber range report, 2026-12-01 (secondary summary checked 2026-12-12).
