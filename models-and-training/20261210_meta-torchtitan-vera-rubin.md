---
type: Technical Report Note
title: "TorchTitan×Vera Rubinで事前学習スループット最大4倍"
description: "816B MoEワークロードで初期GB300比最大4倍。内訳は最適化2倍＋移行2倍で、ルーティング条件の不一致が原典に明記される。"
tags: [model, meta, training, torchtitan]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: pytorch
    resource: https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/
    title: "Meta and NVIDIA Accelerate a Muse Spark Open Pretraining Workload 4x"
    author: Meta / NVIDIA
    last_modified: 2026-12-10
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-10
---

# Overview
MetaとNVIDIAは2026年12月10日、Muse Spark Open（816B MoE）の事前学習を模したワークロードで、初期GB300 NVL72ベースライン比でGPUあたり学習スループット最大4倍を報告した。内訳はGB300上でのTorchTitan共同最適化で2倍、Vera Rubin NVL72移行と追加最適化でさらに2倍である。共同自己報告であり、ベンチマークレシピはdraft PRで公開されている。

# Key findings
- 測定条件は単一ラック64 GPU、系列長32K、約2.1Mトークン/ステップの短時間定常測定。MXFP8で最大4倍、BF16で約3倍。
- 最適化ランはforce-balanced expert routing、初期ベースラインはlearned routingであり、ルーティング条件が同一でない点が原典に明記される。4倍は初期の未調整ベースライン比であり、ハードウェア単体の性能比ではない。目標損失までの時間、電力、総コストは非報告。

# Verification status
PyTorch公式ブログ原典を2026-12-12に確認した。独立再現は未実施。

# Implications for agent development
- 速度倍率はベースライン条件（調整済みか、条件一致か）とセットで読む。自環境の計測でも条件不一致を明記する。

# Relations
- [モデルと学習まとめ](summary.md)
- [Muse Spark Open](20261015_muse-spark-open.md)

# Citations
- Meta / NVIDIA, PyTorch Blog, 2026-12-10. https://pytorch.org/blog/meta-and-nvidia-accelerate-a-muse-spark-open-pretraining-workload-4x-on-vera-rubin-nvl72-with-torchtitan/
