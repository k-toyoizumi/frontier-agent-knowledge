---
type: Model Release
title: "Google Gemini Live 1 / Live Duplex 1: 全二重の音声・映像対話"
description: "聞く・見る・話すを同時に行う全二重モデルDuplex 1と、本番音声エージェント向けLive 1。Tau-Bench 3.0 Voice 88.0%、Full-Duplex-Bench v1.5 88.4%、キャッシュ95%割引、SynthID。"
tags: [google, gemini, voice, full-duplex, models-and-training]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/
    title: "Gemini Live 1 and Gemini Live Duplex 1"
    author: Google DeepMind
    last_modified: 2026-12-16
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-16
---

# Overview
Googleは2026年12月16日、Gemini Live 1とGemini Live Duplex 1を発表した。両モデルはGemini 4 Liveの基盤を更新した低遅延の音声・映像対話モデルで、役割が分かれる。Live 1は70以上の言語・2,000以上の声で本番音声エージェントを回す生産モデル、Duplex 1はGoogle初の全二重（full-duplex: 聞く・見る・話すを同時に行う）モデルで、主に英語最適化。AI StudioとLive Interactions APIで提供され、Live 1はGeminiアプリのモバイルにも入った。

# Key findings
- 全二重の実装: 入力音声、ライブ映像、自分の発話を単一の連続ストリームに織り込み、話しながらカメラ・画面を見続けられる。相づち、割り込みによる誤りの指摘、議論での反論といった「会話の場の共有」が設計目標。
- 数値（Google公表、条件は原典参照）: Duplex 1はArtificial Analysis Speech-to-Speech Indexで1位、Live 1は3位。Full-Duplex-Bench v1.5（割り込み・相づち・背景音声・脇の会話の4課題平均）88.4%。Live 1はSierra Tau-Bench 3.0 Voiceのタスク完了率88.0%（前世代79.2%から）。いずれも自社公表値で、第三者再現は未確認。
- 新ベンチマークLiveAV-Bench: 音声だけの全二重評価では測れない、ライブ映像が流れる中での割り込み処理、映像Q&A、画面理解、視覚的幻覚の回避を測る。手法と結果の論文が公開された。
- コストと安全: 両モデルとも暗黙的コンテキストキャッシュでキャッシュ入力95%割引。連続音声・映像の監視、相づちが有害内容を肯定しない配慮など安全評価を適応し、全音声ストリームにSynthID透かしを入れる。モデルカードも公開された。

# Implications for agent development
- 音声エージェントの設計単位が「ターン」から「連続ストリーム」へ移る。割り込み、相づち、並行する視覚入力を前提に状態管理と停止条件を設計する必要がある。
- 長い音声セッションではキャッシュ割引がコストを支配する。文脈の保持と要約のタイミングが単価に直結する。
- 連続監視型の入力は、見せない範囲の制御と透かし・出所表示をセットで設計する。Skydiveの画面常時送信と同じ論点である。

# Relations
- [モデルと学習まとめ](summary.md)
- [Gemini Transcribe 1](20261210_gemini-transcribe-1.md)
- [Meta Muse Realtime Voice](20261217_meta-muse-realtime-voice.md)

# Citations
- Gemini Live 1 and Gemini Live Duplex 1, Google, 2026-12-16, checked 2026-12-18. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/
