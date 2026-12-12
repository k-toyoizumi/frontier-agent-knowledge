---
type: Technical Report Note
title: "Gemini Transcribe 1 / Live 1モデルカード"
description: "音声専用モデル2種。最大8時間、93言語。安全性は既存評価の流用でT/CCL到達見込みなしと自己評価。WERは二次のみ。"
tags: [model, google, audio, transcription]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: card
    resource: https://deepmind.google/models/model-cards/gemini-transcribe-1/
    title: "Gemini Transcribe 1 & Live 1 Model Card"
    author: Google DeepMind
    last_modified: 2026-12-10
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-10
---

# Overview
Google DeepMindは2026年12月10日にGemini Transcribe 1とTranscribe Live 1のモデルカードを公開した。Gemini 3 Proから適応した音声→テキスト専用モデルで、Transcribe 1は最大8時間のバッチ文字起こし、単語単位タイムスタンプ、15分未満で最大8話者分離、93言語対応。Live 1はリアルタイム向けで88言語、文脈32K（Transcribe 1は1M）。知識カットオフは2025年1月。

# Key findings
- フロンティア安全性はGemini 3.1 Proと3.7 Flashの評価を流用し、両モデルともTracked/Critical Capability Levelsに到達せず、Transcribeに有意な新能力はないため到達見込みなしとGoogleは主張する。自己評価であり、評価の流用条件（能力が増えていないことの根拠）が前提になる。
- WER 2.2%等の性能数値はカード本文で確認できず、Google発表経由の二次引用のみであるため数値として確定しない。

# Verification status
モデルカード原典で日付・仕様・流用方式を確認した。性能数値の原典確認が残るため `draft` とする。

# Implications for agent development
- 専用モデルへの評価流用は「能力が増えていない」根拠とセットで記録する。流用を無条件の安全証明として扱わない。

# Relations
- [モデルと学習まとめ](summary.md)
- [Gemini 4 Audio](20261202_gemini-4-audio.md)

# Citations
- Google DeepMind, "Gemini Transcribe 1 & Live 1 Model Card", 2026-12-10. https://deepmind.google/models/model-cards/gemini-transcribe-1/
