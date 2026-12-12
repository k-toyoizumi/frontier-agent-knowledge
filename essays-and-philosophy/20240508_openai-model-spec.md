---
type: Essay Note
title: "Model Spec"
description: "OpenAIのモデル行動仕様。目的・規則・既定行動の三層と指示の優先順位（指揮系統）でモデルの望ましい行動を規定し、CC0で公開される。"
resource: https://openai.com/index/introducing-the-model-spec/
tags: [model-spec, openai, governance]
status: stable
stale_after: 2027-06-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:25:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://openai.com/index/introducing-the-model-spec/
    title: "Model Spec"
    last_modified: 2024-05-08
x-pola-company: openai
x-pola-category: essays-and-philosophy
x-pola-published: 2024-05-08
x-pola-voice: company-official
---

# Overview
OpenAIの公開行動仕様（初版2024年5月8日、2025年2月12日更新、2025年12月18日版あり）。CC0で公開され、他者も利用できる。

# Key ideas
- 三層構造: 目的、規則、既定行動。
- 指示の優先順位（プラットフォーム＞開発者＞ユーザー＞ガイドライン）という指揮系統を中心に、衝突時のトレードオフの解き方を示す。
- レッドライン原則と、カスタマイズ可能性・知的自由の両立を扱う。

# Voice
会社公式文書。

# Implications for agent development
- エージェントの指示階層設計（優先順位と上書き規則）の実務的雛形。
- Anthropicの憲法と並ぶ「公開された行動仕様」の代表例であり、両者の比較が設計判断に使える。

# Relations
- [思想とエッセイまとめ](summary.md)
- [Claudeの憲法](20260122_claudes-new-constitution.md)
- [Our principles](20260401_openai-our-principles.md)

# Citations
- OpenAI, "Introducing the Model Spec", 2024-05-08. https://openai.com/index/introducing-the-model-spec/
- OpenAI, Model Spec 2025-02-12. https://model-spec.openai.com/2025-02-12.html
