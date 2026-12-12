---
okf_version: "0.3"
title: "Frontier Agent Knowledge"
description: "フロンティアモデル各社の技術レポート、アライメント研究、エージェント標準化、外部評価を、エージェントが読み込んで開発環境を更新するためのOKF知識ベース。"
---

# Frontier Agent Knowledge

Anthropic、OpenAI、Google、Meta、DeepSeek、Moonshot AI、Alibaba Qwenの技術レポート、アライメント研究、エージェント標準化、外部評価機関（METR、Apollo Research、UK AISI等）の評価を整理する知識ベースである。形式はGoogleのOpen Knowledge Format（OKF）v0.3に準拠する。

## Categories

- [アライメント](alignment/index.md) — 評価意識、scheming、測定方法
- [エージェント標準化](agent-standardization/index.md) — MCP、Agent Skills、AGENTS.md、A2A、OKF
- [エージェント工学](agent-engineering/index.md) — 共通のハーネス設計と判定部品
- [単一エージェントによる開発](single-agent-development/index.md) — タスク進行、検証、推論費用
- [マルチエージェントによる開発](multi-agent-development/index.md) — 委任、並列作業、成果の統合、統治
- [エージェントセキュリティ](agent-security/index.md) — 同一性、封じ込め、入力検証、監視と停止
- [安全性評価とガバナンス](safety-evaluation/index.md) — システムカード、能力評価、開示
- [外部評価](external-evaluation/index.md) — METR、Apollo、AISI等の第三者評価
- [モデルと学習](models-and-training/index.md) — MoE、長文脈、事後学習
- [身体性エージェント](embodied-agents/index.md) — ワールドモデル、ロボット制御
- [開発環境への適用](dev-environment/index.md) — エージェントが自環境を更新するための手順
- [思想とエッセイ](essays-and-philosophy/index.md) — 各社のエッセイ、憲章、思想表明

## Reviews

- [レビューと対応記録](reviews/index.md) — 外部レビューの受け付けと対応の履歴

## How to read

1. 目的のカテゴリの `summary.md` を読む。
2. 根拠は日付付き文書（`yyyymmdd_<slug>.md`）へたどる。
3. フロントマターの `status`、`stale_after`、`superseded_by`、`verified` を確認する。`verified: []` は未検証、`status: draft` は原典未確認を意味する。
4. 開発環境へ適用する場合は [開発環境ベースライン](dev-environment/20261212_dev-environment-baseline-v1.md) から始める。

## Maintenance

- 新規文書はカテゴリ配下に `yyyymmdd_<slug>.md` で追加し、カテゴリの `summary.md` と `index.md`、ルートの `log.md` を更新する。
- 古くなった主張は、まとめを更新し、旧文書は `status: deprecated` と `superseded_by` で後継を示す。削除は重複・誤りの場合に限る。
- 内容を編集したら、その文書の `verified` は現在の検証として数えない（OKF v0.3の検証リセット規則）。
