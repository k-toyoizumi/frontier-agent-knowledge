---
type: Model Note
title: "Muse Spark Open: 816BオープンウェイトMoE"
description: "816B総量・42BアクティブのMoEが独自ライセンスで公開され、ホスト型ガードレールなしでも堅牢になる追加の安全性事後学習が明示された。"
tags: [meta, open-weights, moe]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: muse-spark-open
    resource: https://www.digitalapplied.com/blog/meta-muse-spark-open-open-weights-licence-hardware
    title: "Muse Spark Open (secondary)"
    author: Secondary explanation
    last_modified: 2026-10-15
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-10-15
x-pola-verification: secondary-only
---

# Overview
Metaは2026年10月15日にMuse Spark Openを公開した。816B総量／42BアクティブのMoE（256専門家中8活性化、62層）、1.8BのPerception Encoder、1M文脈、テキスト・画像・動画・音声入力に対応する。

# Key findings
- 配布はBF16約1.6TBとNVFP4約530GB。実行にはNVFP4で700GB超VRAM、BF16で2TBが目安である。
- Meta報告（xhigh努力時）ではGPQA Diamond 89.0、Terminal-Bench 2.1 76.4、MCP-Atlas 89.2、JobBench 61.8。
- ホスト型製品のシステムガードレールなしでも堅牢になるよう、追加の安全性事後学習を施したとされる。
- ライセンスは独自のMuse Model Licenseであり、OSI準拠のオープンソースではない。

# Verification status
Meta公式発表・モデルカードを二次解説経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 「開いた重み」の安全スコアはホスト型と別物であり、追加の安全性事後学習がその差を埋める手段として明示された。
- 自前運用の可否は総量とメモリで決まる。

# Relations
- [モデルと学習まとめ](summary.md)
- [Muse Wonder](20261012_muse-wonder.md)
- [DeepSeek V4 Proの第三者評価](../safety-evaluation/20261125_deepseek-v4-pro-concordia-audit.md)

# Citations
- Meta, Muse Spark Open announcement and model card, 2026-10-15 (secondary explanation checked 2026-12-12).
