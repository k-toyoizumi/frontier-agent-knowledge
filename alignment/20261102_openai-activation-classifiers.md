---
type: Alignment Finding
title: "OpenAI: 活性化分類器による安全性監視"
description: "OpenAIはGPT-5.6以降、内部活性化を読む軽量分類器を全応答へ配備し、テキスト監視よりジェイルブレイクに頑健で、モデル能力とともに性能が上がると報告した。"
resource: https://openai.com/safety-alignment/training-activation-classifiers/
tags: [alignment, monitoring, interpretability, openai]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: openai-activation-classifiers
    resource: https://openai.com/safety-alignment/training-activation-classifiers/
    title: "Training activation classifiers for safety and alignment"
    author: OpenAI
    last_modified: 2026-11-02
x-pola-company: openai
x-pola-category: alignment
x-pola-published: 2026-11-02
---

# Overview
OpenAIは2026年11月2日に、内部活性化（activations）を読む軽量分類器を安全性とアライメントの監視に使う手法を開示した。GPT-5.6以降、内部・外部の全アシスタント応答に配備されている。

# Key findings
- トークン単位で同期スコアリングし、生成途中の中断、ツール呼び出しのブロック、推論モデルによる精査への一時停止が可能である。
- 企業実験では、テキスト分類器よりテストしたジェイルブレイクに頑健で、監視対象モデルの能力とともに性能が向上した。
- 事後学習チェックポイント間では転移するが、事前学習量の違いでは転移が弱い。新基盤モデルごとに再学習が必要である。
- 学習した挙動しか検出できず、図表は内部実験で配備版と一致しない場合があると限界を明記する。

# Implications for agent development
- テキスト監視と内部活性化監視は補完関係にある。片方だけに依存しない。
- 自前運用ではプローブの再学習コストと、監視対象と同系統であることの相関リスクを織り込む。
- 監視可能性（monitorability）自体が世代で下がる可能性と併せて読む。

# Relations
- [アライメントまとめ](summary.md)
- [ミスアライメント検知の監視アーキテクチャ](20261029_openai-detecting-misalignment-monitoring.md)
- [AISI: 監視可能性の低下](../external-evaluation/20261212_aisi-monitorability-decline.md)

# Citations
- OpenAI, "Training activation classifiers for safety and alignment", 2026-11-02.
