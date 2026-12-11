---
type: Model Note
title: "Gemini 4 Audio（Live / Live Translate）"
description: "初回音声まで0.39秒とタスク完了率の同時改善により、音声経由のツール実行が実用域に入った。"
resource: https://deepmind.google/models/model-cards/gemini-4-audio/
tags: [google, gemini, audio, voice-agent]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: gemini4-audio
    resource: https://deepmind.google/models/model-cards/gemini-4-audio/
    title: "Gemini 4 Audio Model Card"
    author: Google DeepMind
    last_modified: 2026-12-02
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-02
---

# Overview
Googleは2026年12月2日にGemini 4 LiveとLive Translateを発表した。基盤はGemini 3 ProとHydrogenの拡張で、知識カットオフは2025年1月である。

# Key findings
- Gemini 4 Liveは初回音声まで0.39秒（前世代比3倍超高速）、Tau Voice v2 79.6%（前世代65.1%、high thinking時）。
- Live Translateは70超言語で翻訳開始を3秒超から2秒未満へ短縮した。開発者向けに2,000超のプリセット音声がある。
- FSF上はT/CCL到達の見込みなしと評価された。

# Implications for agent development
- 音声エージェントでは「速さ×タスク完了率」の同時改善が進み、音声経由のツール実行が実用域に入った。

# Relations
- [モデルと学習まとめ](summary.md)
- [Gemini 4 Hydrogen](20261112_gemini-4-hydrogen.md)

# Citations
- Google DeepMind, Gemini 4 Audio Model Card; Google blog, 2026-12-02.
