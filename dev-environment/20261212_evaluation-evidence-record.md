---
type: Playbook
title: "評価結果の根拠記録"
description: "モデル、実行条件、出典と比較可能性を合わせて記録する。"
status: stable
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "../safety-evaluation/20261210_anthropic-model-7-risk-update.md"
  - resource: "../external-evaluation/20261116_openai-embedded-assessments.md"
  - resource: "../external-evaluation/20261208_aisi-kimi-k3-1-pro-vs-mythos-5.md"
  - resource: "../external-evaluation/20261209_apollo-scheming-assessments.md"
---

# 評価を引用・比較するときの記録

| 項目 | 記録する内容 |
|---|---|
| 来歴 | 原典URL、節・表、測定者、資金源、アクセス条件、公表権 |
| 測定対象 | モデルと版、精度形式、APIか自前配備か、安全策の状態 |
| 実行条件 | 課題・版、ハーネス・ツール、推論努力、予算、再試行、評価日 |
| 結果 | 指標、分子・分母、中断と除外、区間、費用集計の範囲 |
| 利用判断 | 直接比較可・条件付き・比較不可、適用できる範囲、再確認条件 |

公表者の測定を他者が転載した場合は、転載者を測定者として数えない。条件の欠落は「不明」と記録する。課題または予算が違う場合は成績を横並びに順位付けせず、読者に条件差を示す。安全性の陰性結果には陽性対照の検出率と中断の扱いを添える。

本書は参照用であり、読者側の許可や実行条件は読者自身の環境で決める。

- [評価チェックリスト](20261212_alignment-evaluation-checklist.md)
- [社内評価条件が異なる例](../safety-evaluation/20261210_anthropic-model-7-risk-update.md)
- [第三者が提供者のモデルを測定した例](../external-evaluation/20261208_aisi-kimi-k3-1-pro-vs-mythos-5.md)
