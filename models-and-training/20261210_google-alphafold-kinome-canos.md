---
type: Technical Report Note
title: "Google: AlphaFold KinomeとCANOS（電力系統）"
description: "キナーゼ予測1.5億件超を公開し、電力混雑緩和をミリ秒で解く物理制約モデルを報告。いずれも自己報告・シミュレーション段階。"
tags: [model, google, science, alphafold]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: blog
    resource: https://deepmind.google/blog/
    title: "Google DeepMind Blog"
    author: Google DeepMind
    last_modified: 2026-12-10
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-10
---

# Overview
Google DeepMindは2026年12月10日にAlphaFold Kinome、12月11日にCANOS-PST/CANOS-Switchを発表した。KinomeはAlphaFold 3基盤でキナーゼがどのタンパク質のどの部位を修飾するかを予測し、EMBL-EBIと共同で6種について1億5000万件超の事前計算予測をAlphaFold Databaseで公開した。CANOSは電力系統の混雑緩和をグラフニューラルネットワークと微分可能電力潮流ソルバーでミリ秒単位に解く物理制約付きモデルである。

# Key findings
- Kinomeは未見のヒト部位に対し372種のキナーゼ候補から正解を平均上位12位に順位付けした（ペプチドスクリーン33位）。査読前の自己報告である。
- CANOS-PSTは合成網で総線路過負荷を31%削減（従来最適化器と同等、2〜3桁高速）、CANOS-Switchは21%削減。実系統ではなくシミュレーションであり、DeepMind自身が制御室投入前の専門家検証を前提とする。

# Verification status
DeepMindブログ一覧で掲載を確認したが、個別記事URLと数値の原典直接確認が残るため `draft` とする。

# Implications for agent development
- 物理制約をモデルに組み込む設計は、制約違反を後段検証だけに頼らない形として転用できる。シミュレーション結果と実運用結果を分けて記録する。

# Relations
- [モデルと学習まとめ](summary.md)
- [CellGemma](20261201_cellgemma.md)

# Citations
- Google DeepMind Blog, December 2026. https://deepmind.google/blog/
