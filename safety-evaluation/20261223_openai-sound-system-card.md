---
type: Technical Report Note
title: "OpenAI Sound: 音生成モデルとシステムカード"
description: "ChatGPT/Codex向けテキスト→音生成。違反3類型と入出力分類器、最低遮断率96.3%、SynthID透かし。"
tags: [openai, audio, system-card, watermark]
status: stable
stale_after: 2027-03-26T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-26T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://deploymentsafety.openai.com/sound
    title: "Sound System Card"
    last_modified: 2026-12-23
x-pola-company: openai
x-pola-category: safety-evaluation
x-pola-published: 2026-12-23
---

# Overview
OpenAIは2026-12-23、ChatGPTとCodexで効果音・環境音・インストゥルメンタル音楽・台本付き音声を生成する専用モデルのシステムカードを公開した。有料プラン（Go以上）で利用でき、APIは未提供、既存音声の編集と声のクローンは非対応。学習データは提携先の音楽データ、人手提供・生成データ、公開非音楽データで、個人情報低減のフィルタリングを行うとOpenAIは述べる。

# Key findings
- リスクを3類型に分ける: 違反する台本そのもの（例: 銀行員を装う詐欺）、無害な文を意味変える声の演技（トーン・間）、台詞なしの効果音・非言語音による描写。
- 対策は入力審査と出力審査の2分類器。合成リクエストと既存音声安全性評価を基にした評価では、複合遮断率の最低が自傷96.3%、性的コンテンツ96.6%。見逃しは露骨でない性的示唆など低深刻度の演技が中心とOpenAIは報告する。評価は特定リスク向けで通常利用を代表しないと明記。
- 生成音声にはGoogle DeepMindのSynthID透かしを埋め込み、公開検証ツールで確認できる。短いクリップや混合音では検出が難しくなる。

# Implications for agent development
- マルチモーダル生成の安全性は「内容」だけでなく演技・効果音という非言語チャネルまで評価対象に広げる必要がある。テキスト審査の流用では足りない。
- 透かしは検出限界（短尺・混合）を明記して初めて運用判断に使える。遮断率も評価集合の作り方とセットで読む。

# Relations
- [安全性評価まとめ](summary.md)

# Citations
- OpenAI, Sound System Card, 2026-12-23. https://deploymentsafety.openai.com/sound
