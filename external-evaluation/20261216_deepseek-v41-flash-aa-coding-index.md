---
type: External Evaluation
title: "Artificial Analysis: DeepSeek V4.1 Flash 1214のコーディング評価"
description: "Coding Agent Index 49でKimi K3.1 Proと同点、費用0.43ドル/タスク対2.94ドル。ハーネス込み測定（二次経由、draft）。"
tags: [deepseek, moonshot, artificial-analysis, coding]
status: draft
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://alphasignal.ai/news/deepseek-s-v4-1-flash-ties-the-best-open-model-using-85-fewer-active-parameters
    title: "DeepSeek V4.1 Flash Ties Kimi (secondary)"
    last_modified: 2026-12-16
x-pola-company: deepseek
x-pola-category: external-evaluation
x-pola-published: 2026-12-16
---

# Overview
評価会社Artificial Analysisが2026年12月16日に公表したとされる測定。DeepSeek V4.1 Flash 1214（12月14日公開、既収録）がCoding Agent Index v2.1で49点、10月版1017の37点から12点上昇し、オープンウェイト首位のKimi K3.1 Proと同点。

# Key findings
- 条件: 最大推論努力、DeepSeek Harness使用（長会話を圧縮し1M文脈上限に当たらなかった）。Kimi側はKimi Code CLI。ハーネス込みの比較でありモデル単体比較ではない。
- 内訳: Terminal-Bench 4.1が28%→54%。DeepSeek自社報告はClaude Code使用で61.1%であり、同一ベンチでもハーネスと実施者で7点差。
- 費用は0.43ドル/タスク対Kimi 2.94ドル。規模は総552B・活性16B対総2.8T・活性104B（二次報道）。

# Verification status
Artificial Analysis原典を直接確認できず二次経由のdraft。資金源・公表権は未確認。

# Implications for agent development
- ベンチマーク数値はハーネスとセットで読む。圧縮の有無が文脈上限への到達を左右し、スコア差の主因になりうる。

# Relations
- [外部評価まとめ](summary.md)

# Citations
- 二次報道: https://alphasignal.ai/news/deepseek-s-v4-1-flash-ties-the-best-open-model-using-85-fewer-active-parameters （2026-12-16）
