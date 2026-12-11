---
type: Engineering Note
title: "Gemini Decision 1: 判定専用モデル"
description: "GoogleのGemini Decision 1は候補を単一パスで採点し確率と信頼度を返す。"
tags: [google, decision, routing, agent-engineering]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/"
x-pola-company: google
x-pola-category: agent-engineering
x-pola-published: 2026-11-11
x-pola-verification: primary-scoped
---

# 要点

GoogleのGemini Decision 1は候補を単一パスで採点し確率と信頼度を返す。

提供者の公称全体遅延は150〜250ms、入力100万トークンあたり0.10米ドル、出力課金なし。別集計の順位は保留し、候補外の正解を含むテストを置く。

## 根拠と関連文書

[資料1](https://blog.google/innovation-and-ai/technology/developers-tools/gemini-decisions-api/) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/agent-engineering/20261111_gemini-decision-1.md)

- [エージェント工学まとめ](summary.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)
