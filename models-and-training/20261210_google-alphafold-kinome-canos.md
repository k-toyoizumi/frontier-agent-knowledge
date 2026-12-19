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
  - id: canos
    resource: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/
    title: "CANOS-PST and CANOS-Switch: Easing power grid congestion"
    author: Google DeepMind
    last_modified: 2026-12-11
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
- CANOS-PSTは1,000超の変電所・29基PSTの合成網で総線路過負荷を31%削減（従来最適化器と同等、2〜3桁高速）、CANOS-Switchは15スイッチの類似網で21%削減（高速近似ソルバー10%の2倍超、低速・高精度最適化器20%と同等）。評価は米国送電網を模した合成データとARPA-E Grid Optimization Competitionデータで、実系統ではなくシミュレーションである。DeepMind自身が制御室投入前の専門家のオフライン評価と実運用比較を前提とし、複数機器の同時協調は今後と明記する（公式ブログ原典で2026-12-13確認）。

# Verification status
CANOSは個別記事URLと数値を公式ブログ原典で確認した（2026-12-13）。AlphaFold Kinome側の個別原典確認が残るため、文書全体は `draft` を維持する。

# Implications for agent development
- 物理制約をモデルに組み込む設計は、制約違反を後段検証だけに頼らない形として転用できる。シミュレーション結果と実運用結果を分けて記録する。

# Relations
- [モデルと学習まとめ](summary.md)
- [CellGemma](20261201_cellgemma.md)

# Citations
- Google DeepMind Blog, December 2026. https://deepmind.google/blog/
