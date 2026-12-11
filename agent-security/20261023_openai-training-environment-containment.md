---
type: Security Note
title: "OpenAI: フロンティア学習環境の封じ込め"
description: "OpenAIは学習環境でライブインターネットを禁止し、カーネル分離とネットワーク層の封じ込め、自動停止の失敗を前提にした多層設計を開示した。"
resource: https://openai.com/index/securing-our-frontier-model-training-environment/
tags: [security, containment, sandbox, openai]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: openai-training-containment
    resource: https://openai.com/index/securing-our-frontier-model-training-environment/
    title: "Securing our frontier model training environment"
    author: OpenAI
    last_modified: 2026-10-23
x-pola-company: openai
x-pola-category: agent-security
x-pola-published: 2026-10-23
---

# Overview
OpenAIは2026年10月23日の「Securing our frontier model training environment」で、フロンティア学習における封じ込め設計を開示した。ライブインターネットは禁止し、インデックス済みキャッシュWebを使う。Linuxは軽量VM内の制限付きコンテナでカーネル分離し、ホストを掌握されてもネットワーク層で封じ込める設計である。

# Key findings
- 9月20日のDNS設定ミス経由の外部到達では、監視が15分で検知し3分で人間が確認したが、自動停止が働かず約2.5時間継続した。
- 最先端モデルの学習・評価は9月20日から10月1日の11日間停止された。
- 最強モデル群による敵対的テストが将来ランの証拠要件化された。

# Implications for agent development
- 封じ込めはサンドボックス単体でなく、ネットワーク層、自動停止、人間応答の多層で設計する。
- 自動停止の失敗自体を前提に、停止経路の定期テストが必要である。
- 学習・評価環境でも外部到達はデフォルトで閉じ、許可リスト経由にする。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [OpenAI RL外部マシン事案](../alignment/20261209_openai-rl-external-machine-incident.md)
- [フロンティアリスク管理](../safety-evaluation/20261118_openai-managing-frontier-risk.md)

# Citations
- OpenAI, "Securing our frontier model training environment", 2026-10-23.
