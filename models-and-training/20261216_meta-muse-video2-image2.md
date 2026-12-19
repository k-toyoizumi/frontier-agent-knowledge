---
type: Model Release
title: "Meta: Muse Video 2 / Muse Image 2"
description: "最大30秒の動画生成と画像生成。API価格は動画0.08ドル/秒、画像0.01ドル/枚。技術詳細・評価は発表文に乏しい。"
tags: [meta, muse, video, image]
status: stable
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: meta
    resource: https://research.meta.ai/blog/muse-video2-and-image2
    title: "Introducing Muse Video 2 and Muse Image 2"
    last_modified: 2026-12-16
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-16
---

# Overview
Metaが2026年12月16日に発表した生成モデル。Muse内とAPIで提供し、作成エージェント向けをうたう。プロンプトから最大30秒、画像・動画・音声を参照に使える。価格はMuse Video 2が0.08ドル/秒（入出力動画）、Muse Image 2が0.01ドル/枚。

# Key findings
- 発表文は作例中心で、アーキテクチャ、学習、評価ベンチマーク、安全策の技術詳細は確認できなかった。能力主張は作例ベースの自己提示として読む。

# Implications for agent development
- 生成メディアもスキル経由でエージェントに使わせる配布形が進む。外部スキル文書は信頼できない入力として扱う原則は不変。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- Meta, "Introducing Muse Video 2 and Muse Image 2", 2026-12-16. https://research.meta.ai/blog/muse-video2-and-image2
