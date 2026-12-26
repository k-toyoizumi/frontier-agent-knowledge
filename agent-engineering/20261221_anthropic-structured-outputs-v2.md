---
type: Technical Report Note
title: "Anthropic Structured Outputs v2: スキーマ一致保証の終了"
description: "Opus/Sonnet 5.6ではJSONとstrictツール使用でスキーマ一致が保証されず、schema_enforcement_failedで終わる。公式変更履歴で確認。"
tags: [anthropic, structured-outputs, api, breaking-change]
status: stable
stale_after: 2027-03-24T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-24T08:35:00+09:00 }
verified: []
sources:
  - id: anthropic
    resource: https://claude.com/changelog/structured-outputs-v2
    title: "Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6"
    last_modified: 2026-12-21
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-21
---

# Overview
Anthropic公式変更履歴（2026-12-21、原典確認）。Claude Opus 5.6 / Sonnet 5.6のStructured Outputs v2は破壊的変更で、APIは応答がスキーマに一致することを保証しない。JSON出力とstrictツール使用の両方に適用される。

# Key findings
- 一致できない応答は新しい停止理由schema_enforcement_failedで終わる。Amazon Bedrockでは当面400エラーとなり、両対応が必要。
- 二次整理によればHTTP 200で返り課金され、SDKは自動再試行せず、Message Batchesではsucceeded扱い。strictツール呼び出しは不一致時に応答から外れる。入力にない値を埋める場合はrequired＋null許容が推奨され、enumの大文字小文字は5.5より正確になったとされる。
- 同日の他変更（二次整理）: Sonnet 5.6はthinking常時有効、thinking要約はストリーミングされず一括到着、Opus 5.6は原則30日データ保持必須。

# Implications for agent development
- スキーマは「サーバーが守る壁」から「自前で検査する契約」へ。stop_reason確認→自前検証→限定再試行を標準形にし、検証なしでJSONを信頼しない。
- モデルID更新はAPI契約の変更として扱い、移行チェックリスト（停止理由、保持要件、thinking挙動）を通す。MCPツールスキーマの非標準キーワード（nullable等）も400対象になりうる。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- Anthropic, "Structured outputs change on Claude Opus 5.6 and Claude Sonnet 5.6", 2026-12-21. https://claude.com/changelog/structured-outputs-v2
