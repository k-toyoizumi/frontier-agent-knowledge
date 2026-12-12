---
type: Technical Report Note
title: "Meta: Universal Brain ModelとBrain Perception Decoder"
description: "5装置を単一エンコーダで読む基盤モデルと、fMRIから動画・音声・言語を再構成するデコーダ。いずれも自己報告・未査読。"
tags: [model, meta, neuroscience, fmri]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: ubm
    resource: https://github.com/facebookresearch/universal-brain
    title: "Universal Brain Model"
    author: Meta FAIR
    last_modified: 2026-12-09
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-10
---

# Overview
Meta FAIR Brain & AIチームは2026年12月9〜10日にUniversal Brain Model（UBM）とBrain Perception Decoderを公開した。UBMはEEG、MEG、頭蓋内EEG、fMRI、fNIRSの5装置を単一の共有Transformerエンコーダで読む基盤モデルで、113,000時間の公開記録で事前学習した。公開チェックポイントは1.6M〜85Mで、308Mのlargeは未公開。Brain Perception DecoderはUBMのfMRI版を微調整し、最大30秒のfMRIから動画・音声・言語の特徴を予測して生成モデルで描画する。

# Key findings
- UBMは自社ベンチマークNeuralBench（74タスク）で全5装置1位と主張するが、トップ数値は未公開の308Mモデル由来とされ公開重みでは再現できない。自己報告であり独立再現は未確認。
- Decoderの学習データは4名・262.5時間。retrieval数値（既見映画で映像0.889等）は二次集計経由であり、原典PDFの直接精読が残る。生成モデルが実在しない詳細を補う点は原稿自体が警告している。臨床診断用途は対象外とされる。

# Verification status
GitHub公式リポジトリで公開物を確認した。ベンチマーク数値の原典精読が残るため `draft` とする。

# Implications for agent development
- 未公開モデル由来の数値を公開モデルの性能として引用しない。再現可能なチェックポイントと数値の対応を記録する。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- Meta FAIR, "Universal Brain Model", 2026-12-09. https://github.com/facebookresearch/universal-brain
