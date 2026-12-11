---
type: Model Note
title: "Muse Wonder: Meta初のフロンティア級モデル"
description: "Metaは閉じたフロンティアモデルへ軸足を移し、記憶と持続性を軸に、最強版はAPIに出さない配布形態を取った。"
tags: [meta, muse, frontier, memory]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: muse-wonder
    resource: https://techcrunch.com/2026/10/12/meta-releases-its-first-frontier-model-muse-wonder/
    title: "Meta Muse Wonder (reporting)"
    author: TechCrunch
    last_modified: 2026-10-12
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-10-12
x-pola-verification: secondary-only
---

# Overview
Metaは2026年10月12日にMuse WonderとMuse Wonder Fullを発表した。Meta初のフロンティア級モデルで、1M文脈、テキスト・画像・動画・音声入力、推論努力6段階、ツール呼び出し・構造化出力・コンピュータ操作に対応する。重みは非公開で、FullはAPI提供なし（Muse Code購読者のみ）である。

# Key findings
- 独立系Artificial Analysis Intelligence IndexでWonder Full 56（Sonnet 5.5と同点、Opus 5.5の58に次ぐ）。
- Meta報告（最大努力時）ではDeepSWE 1.1でFull 79.0（Opus 5.5: 74.2）、SWE-Marathon 57.5（Opus 5.5: 46.3）。
- 自社MemoryBenchでWonder 85.6／Full 85.5（Opus 5.5: 81.5）。自社ベンチマークであり、定義自体がMetaの「記憶」の定義に依存する。
- 学習・訓練手法の詳細は非開示である。

# Verification status
Meta公式ブログ本文を直接取得できず、モデルカードを引用する報道で数値を確認した。原典URLの再確認が残るため `draft` とする。

# Implications for agent development
- Metaが「開いたLlama」から「閉じたフロンティア＋記憶と持続性」へ軸足を移した転換点である。
- 最強版がAPIに出ない配布形態は、外部エージェントの再現性を下げる。

# Relations
- [モデルと学習まとめ](summary.md)
- [Muse Spark Open](20261015_muse-spark-open.md)
- [Muse Ember 1.1](20261208_muse-ember-1-1.md)

# Citations
- Meta, Muse Wonder announcement, 2026-10-12 (reporting checked 2026-12-12).
