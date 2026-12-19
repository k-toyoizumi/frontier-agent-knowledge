---
type: Product Note
title: "Google Geminiエージェント：継続会話と先回り支援"
description: "2026-12-14発表。1つの継続スレッド、Gmail/Calendar連携、パスワードマネージャー経由ログイン、Google Pay購入、電話代行、隔離VM実行。Gemini Liveもエージェント化。"
tags: [google, gemini, agent, proactive, ucp]
status: stable
stale_after: 2027-01-15T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-15T08:35:00+09:00 }
verified: []
sources:
  - id: google
    resource: https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/
    title: "Meet the new Gemini agent"
    author: Google
    last_modified: 2026-12-14
x-pola-company: google
x-pola-category: agent-engineering
x-pola-published: 2026-12-14
---

# Overview
Googleは2026年12月14日、Geminiアプリ内に新しい「Agent」タブを導入した。質問・計画・裏側の用事を1つの継続会話にまとめ、朝のまとめや未払い請求・二重予約などの先回り通知を行う。米国・カナダ・オーストラリア・韓国で無料展開開始、他国は2027年初めの予定。日本での提供時期は原典に記載がない。同時にGemini Liveが新モデルGemini 4 Liveでエージェント化し、70以上の言語で展開する。

# Key findings
- 連携範囲: Gmail、Calendar、Drive、Photos、保存済みログイン。Personal Intelligenceで選択したアプリ横断の文脈を使う。
- 実行能力: 下書き作成、商品調査、Google Password Manager経由のサイトログイン（パスワード非開示）、Google Payでの購入（対象商品は今後UCP経由）、事業者への電話（見積もり・在庫・予約）。
- 安全側の設計としてGoogleが挙げたもの: Activityでの進捗確認と引き継ぎ、送信・購入など重要操作の音声／1タップ承認、裏側のWeb作業はGoogle Cloud Agent Compute Engineのハードウェア隔離VM、履歴と接続アプリの独立したプライバシー制御。
- 能力の数値評価（成功率など）は原典にない。機能説明はGoogleの主張であり、独立検証は未確認。

# Verification status
Google公式ブログ原典を2026-12-15に確認した。モデル名（エージェント本体）や評価数値は原典未記載のため書かない。

# Implications for agent development
- 「継続スレッド＋先回り通知＋重要操作の承認＋隔離VM」という個人エージェントの標準形が、Googleでも確定しつつある。先回りは通知の取捨選択（何を言わないか）が品質を決める。
- ログイン代行と購入代行は、承認境界と予算上限の設計が前提になる。

# Relations
- [エージェント工学まとめ](summary.md)
- [ARDとAI Catalog](../agent-standardization/20261214_ard-ai-catalog.md)

# Citations
- Google, "Meet the new Gemini agent, built to stay steps ahead", 2026-12-14. https://blog.google/innovation-and-ai/products/gemini-app/new-gemini-agent/
