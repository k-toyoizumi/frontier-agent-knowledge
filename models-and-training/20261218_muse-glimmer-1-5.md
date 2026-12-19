---
type: Model Release
title: "Meta Muse Glimmer 1.5: 30B密マルチモーダルのオープンウェイト"
description: "Apache 2.0、1M文脈、単一コンシューマGPU想定。AA Index v5.1で31（AA報告）対Meta引用v5.0.2で34と版差あり。"
tags: [meta, open-weight, multimodal]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://research.meta.ai/blog/muse-glimmer-1-5
    title: "Muse Glimmer 1.5"
    last_modified: 2026-12-18
  - id: model-card
    resource: https://huggingface.co/ml-resources/Muse-Glimmer-1.5-30B
    title: "Muse-Glimmer-1.5-30B model card"
    last_modified: 2026-12-18
x-pola-company: meta
x-pola-category: models-and-training
x-pola-published: 2026-12-18
---

# Overview
Metaは2026年12月18日、30Bパラメータの密（dense）マルチモーダルモデルMuse Glimmer 1.5を発表した。画像・動画入力、テキスト出力、知覚エンコーダ約1.8B、文脈1Mトークン、知識カットオフ2026-02-28。Glimmer 1.0と同一アーキテクチャで、単一コンシューマGPU／Mac・PCでのローカル動作を主眼とする。Apache 2.0でオープンウェイト公開（フル精度＋INT4／NVFP4量子化版＋DFlash-2投機的デコーディング用ドラフタ）。推論パッケージ `muse-inference` もOSS公開された。

# Key findings
- 数値（Meta自己評価、xhigh）: DeepSWE v1.1 74.1（Glimmer 1.0 high 4.4、Qwen4-35B-A3B xhigh 63.0）、Terminal-Bench 4.1-AA 34.9（同0.5／21.2）、AutomationBench-AA 65.0、Agents' Last Exam v1.1 39.7、OSWorld v2.1 32.1、HLE Diamond-AA 24.7。一方AA-Omniscience v1.1は−5.9で知識面は弱点。
- 独立評価との差異: Artificial AnalysisはIntelligence Index v5.1で31（40B未満オープンウェイト最高、次点Qwen4-35B-A3B 24）と報告。Meta原典はv5.0.2で34と引用しており、版の違いに注意。AAはOmniscienceの正確性低下（28%→21%）と幻覚減も指摘する。
- 量子化劣化は16ベンチ平均でINT4 2.0%／NVFP4 1.3%、4bit KVキャッシュで32GB RAMに1M文脈が収まると主張（重み＋1M KVで約22.1GiB／21.8GiB、ランタイム分は別途）。
- 安全性（Meta自己評価、モデルカード）: 緩和後は全リスク領域で「中程度以下」としてオープンウェイト公開を承認。MASK誠実性91.4%、Agentic Misalignmentの不正行動率0.1%。ただし重み公開後はファインチューニング等で安全策を弱体化・除去でき、改変モデルには評価結果が適用されないと明記。

# Implications for agent development
- ローカル実行可能な30B級は、資格情報を外に出さないエージェント構成の選択肢を広げる。評価は版（AA v5.0.2対v5.1）とハーネスを固定して比較する。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- Meta, "Muse Glimmer 1.5", 2026-12-18. https://research.meta.ai/blog/muse-glimmer-1-5
