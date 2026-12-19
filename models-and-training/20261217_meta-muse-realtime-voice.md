---
type: Model Release
title: "Meta Muse Realtime Voice: 会話と委任を分ける音声エージェント基盤"
description: "音声対話モデルが会話を続けながら、推論とツール実行をテキストモデルや自前エージェントへ非同期委任する。Artificial Analysis指数87、入力音声1時間あたり1.41ドル。"
tags: [meta, muse, voice, delegation, models-and-training]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://research.meta.ai/blog/muse-realtime-voice
    title: "Introducing Muse Realtime Voice"
    author: Meta AI Research
    last_modified: 2026-12-17
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-17
---

# Overview
Metaは2026年12月17日、音声対話モデルMuse Realtime Voiceを開発者向けに公開した。Museの音声機能を担ってきたモデルで、Meta Model APIとLiveKit、Pipecat経由で利用できる。中心の設計は非同期委任（asynchronous delegation）で、音声モデルが会話を続けながら、調べものや推論、実行をMuseテキストモデルまたは開発者自身のエージェントが裏で進める。

# Key findings
- 数値（Meta公表）: Artificial Analysis Speech-to-Speech Indexで87、入力音声1時間あたり1.41ドル（音声1.20ドル＋委任先Muse Ember 1.0トークン0.21ドル、2026-12-16時点の同指数）。Metaは同指数の評価が非公開評価に基づく旨を注記しており、順位は暫定として扱う。
- 対応範囲: 70以上の言語で学習し、十分に検証済みとするのは日本語を含む11言語。声は200以上、エンドポイント判定（発話終了の検出）、ペルソナ、委任の振る舞いを調整できる。
- 応答遅延は数百ミリ秒級を狙う自社リアルタイム推論基盤で運用され、既にMuseで数百万件の会話を担っているとMetaは主張する。

# Implications for agent development
- 音声層と推論層の分離は、Googleの全二重方式とは別の解である。会話の滑らかさを音声モデル、正確さとツール実行を委任先に寄せることで、既存エージェントをそのまま音声化できる。
- 委任中も会話が続くため、「作業中であることの伝え方」と、委任結果が返ったときの割り込み方がUXと正確さの両方を決める。
- 音声モデルの単価だけでなく委任先トークンを含めた総コストで比較する。指数の条件（委任先モデル、非公開評価）を確認せずに順位だけを比べない。

# Relations
- [モデルと学習まとめ](summary.md)
- [Google Gemini Live 1 / Live Duplex 1](20261216_gemini-live-duplex-1.md)
- [Muse Ember 1.1](20261208_muse-ember-1-1.md)

# Citations
- Introducing Muse Realtime Voice, Meta AI Research, 2026-12-17, checked 2026-12-18 (official page excerpt; full text fetch was blocked). https://research.meta.ai/blog/muse-realtime-voice
