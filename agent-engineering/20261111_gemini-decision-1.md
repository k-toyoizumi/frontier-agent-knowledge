---
type: Engineering Note
title: "Gemini Decision 1: 判定専用モデル"
description: "選択肢への較正済み確率だけを返す専用モデルにより、ルーティングやポリシー判定を生成モデルから切り離す設計が標準化しつつある。"
tags: [google, decision, routing, agent-engineering]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini-decision-1
    resource: https://analyticsmadesimple.com/tutorials/gemini-decision-1-decisions-api-explained/
    title: "Gemini Decision 1 explained (secondary)"
    author: Secondary explanation
    last_modified: 2026-11-11
x-pola-company: google
x-pola-category: agent-engineering
x-pola-published: 2026-11-11
x-pola-verification: secondary-only
---

# Overview
Googleは2026年11月11日にGemini Decision 1とDecisions APIを発表した。テキスト生成をせず、事前に定義した選択肢への較正済み確率だけを返す専用モデルである。

# Key findings
- 1回のリクエストで最大1,000問（yes/no、2〜255択、順序尺度）を、最大262,144トークンの共有入力に対して単一パスで評価する。
- 価格は入力$0.10/100万トークン、出力トークン課金なし。Google報告ではモデル計算50〜100ms、全体150〜250msである。
- Googleは自社スイートで最低の較正誤差を主張するが、独立系のAA Decision Index v2.1では18モデル中9位と中位である（二次集計）。

# Verification status
Google公式ブログ・モデルページを二次解説経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- ルーティング、ポリシー判定、ツール選択のような「分類・判定」部分を生成モデルから切り離す設計が標準化しつつある。
- 選択肢設計の質が上限を決める。選択肢にない正解は返せないため、選択肢の網羅性と「その他」の扱いを設計する。

# Relations
- [エージェント工学まとめ](summary.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- Google, Gemini Decision 1 / Decisions API, 2026-11-11 (secondary explanation checked 2026-12-12).
