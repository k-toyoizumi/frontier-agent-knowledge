---
type: Technical Report Note
title: "Meta ArtRL: エージェントRLの課題を学習中に書き換える"
description: "報酬分散ゼロの課題群をコーディングエージェントが難易度調整して書き換え、サンドボックス検証後にホットリロードする非同期SDK。Terminal-Bench 2.1で固定課題RLの1.7〜2.0倍の改善幅を主張。"
tags: [meta, reinforcement-learning, agentic-rl, models-and-training]
status: stable
stale_after: 2027-01-14T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-14T08:35:00+09:00 }
verified: []
sources:
  - id: primary-repo
    resource: https://github.com/facebookresearch/ArtRL
    title: "facebookresearch/ArtRL"
    author: Meta FAIR / facebookresearch
    last_modified: 2026-12-13
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-11
---

# Overview
Meta FAIR（facebookresearch）は2026年12月11日に ArtRL（Adaptively Rewriting Tasks Online for Agentic RL）を公開し、12月13日にも更新した。固定の課題プールでRLを回す代わりに、学習と並行して課題そのものを書き換え続ける非同期SDKで、BSD-3-Clauseで公開されている。著者にはUC Berkeley、Meta Superintelligence Labs、Princetonの研究者が含まれると報じられる。

# Key findings
- 仕組みは、報酬の分散がゼロ（全成功か全失敗で勾配信号が消える）になった課題群を検出し、コーディングエージェントがロールアウトのトレースを読んで課題を難しく／易しく書き換え、新しいサンドボックスで検証してから、トレーナーを止めずにホットリロードする。TorchTitan、Tinker、veRL、TRL、OpenRLHF等のRLループへ数行で組み込めるとREADMEは説明する。
- 著者らの数値（自己評価、外部再現は未確認）: Terminal-Bench 2.1、RLのみ（SFTなし）で、Qwen3.5-9Bがベース22.2%から固定課題RL 31.0%、ArtRL 40.2%へ。Qwen3.5-35B-A3Bは39.6%→46.1%、Qwen3.5-122B-A10Bは50.8%→56.0%（step 200）。改善幅は固定課題RLの1.7〜2.0倍、pass@5の課題カバレッジも40.4%→59.6%（9B）等へ広がると主張する。評価条件（89課題、5試行、Terminus-2ハーネス等）は二次報道による補足で、比較は同一ベースモデル・同一ベンチマーク内のものである。
- 課題生成側もエージェントであるため、書き換えの検証を新鮮なサンドボックスで行う点が、報酬ハッキングや壊れた課題の混入を抑える要になっている。Impossible-LiveCodeBenchで309実行中報酬ハッキングゼロという数値も二次報道が伝えるが、原典READMEの範囲では未確認である。

# Implications for agent development
- RLの停滞はモデル側だけでなく課題分布側の問題でもある。全成功・全失敗で信号が消える課題を検出して難易度を再調整する運用は、評価セットの保守にも転用できる。
- 課題を書き換える主体がエージェントである以上、書き換え後の検証（サンドボックスでの再実行、報酬関数の不変条件チェック）を生成と分離することが前提になる。
- 数値は著者の自己評価であり、同一条件での外部再現が出るまでは「主張」として扱う。

# Relations
- [モデルと学習まとめ](summary.md)
- [Mini-Frontier-Lab](../agent-engineering/20261206_meta-mini-frontier-lab.md)

# Citations
- facebookresearch/ArtRL, Meta FAIR, created 2026-12-11, checked 2026-12-14.
