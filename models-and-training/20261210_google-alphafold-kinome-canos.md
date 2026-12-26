---
type: Technical Report Note
title: "Google: AlphaFold KinomeとCANOS（電力系統）"
description: "キナーゼ予測1.5億件超を公開し、電力混雑緩和をミリ秒で解く物理制約モデルを報告。いずれも自己報告・シミュレーション段階。"
tags: [model, google, science, alphafold]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: canos
    resource: https://deepmind.google/blog/canos-pst-and-canos-switch-easing-power-grid-congestion/
    title: "CANOS-PST and CANOS-Switch: Easing power grid congestion"
    author: Google DeepMind
    last_modified: 2026-12-11
  - id: kinome
    resource: https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/
    title: "AlphaFold Kinome: Mapping the internal wiring of the cell"
    author: Google DeepMind
    last_modified: 2026-12-10
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-10
---

# Overview
Google DeepMindは2026年12月10日にAlphaFold Kinome、12月11日にCANOS-PST/CANOS-Switchを発表した。KinomeはAlphaFold 3基盤でキナーゼがどのタンパク質のどの部位を修飾するかを予測し、EMBL-EBIと共同で6種について1億5000万件超の事前計算予測をAlphaFold Databaseで公開した。CANOSは電力系統の混雑緩和をグラフニューラルネットワークと微分可能電力潮流ソルバーでミリ秒単位に解く物理制約付きモデルである。

# Key findings
- Kinomeは未見のヒト部位に対し372種のキナーゼ候補から正解を通常上位12位以内に順位付けした（ペプチドスクリーン33位。公式図の説明は「平均」と書くが、プレプリント表では中央値12.0・平均56.4とされ、表現に食い違いがある）。信頼度上位ティアでは中央値5位、分裂酵母ではゼロショットで中央値4位（109種中）。予測は非商用研究向けに無償公開、重みとコードは査読後公開予定。査読前の自己報告である。
- CANOS-PSTは1,000超の変電所・29基PSTの合成網で総線路過負荷を31%削減（従来最適化器と同等、2〜3桁高速）、CANOS-Switchは15スイッチの類似網で21%削減（高速近似ソルバー10%の2倍超、低速・高精度最適化器20%と同等）。評価は米国送電網を模した合成データとARPA-E Grid Optimization Competitionデータで、実系統ではなくシミュレーションである。DeepMind自身が制御室投入前の専門家のオフライン評価と実運用比較を前提とし、複数機器の同時協調は今後と明記する（公式ブログ原典で2026-12-13確認）。

# Verification status
CANOSは公式ブログ原典で確認済み（2026-12-13）。AlphaFold Kinomeも個別記事原典を確認し（2026-12-20）、draftを解除した。公式図の「平均上位12位」という表現とプレプリントの中央値・平均の食い違いは本文に明記した。

# Implications for agent development
- 物理制約をモデルに組み込む設計は、制約違反を後段検証だけに頼らない形として転用できる。シミュレーション結果と実運用結果を分けて記録する。

# Relations
- [モデルと学習まとめ](summary.md)
- [CellGemma](20261201_cellgemma.md)

# Citations
- Google DeepMind, "AlphaFold Kinome: Mapping the internal wiring of the cell", 2026-12-10. https://deepmind.google/blog/alphafold-kinome-mapping-the-internal-wiring-of-the-cell/
