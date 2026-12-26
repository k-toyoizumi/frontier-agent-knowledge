---
type: Technical Report Note
title: "OpenAI: 研究加速レポート中間更新（2026-12-23）"
description: "未公開内部モデル7件を含む能力指数OECIが2025年約9点・2026年約22点上昇。実験数は2025年基準の2.83倍、API換算支出は44%減でトークンは3%増。"
tags: [openai, research-acceleration, rsi, measurement]
status: stable
stale_after: 2027-03-25T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-25T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://openai.com/index/research-acceleration-jagged-frontier/
    title: "Research acceleration: The jagged frontier (Dec 23 update)"
    last_modified: 2026-12-23
x-pola-company: openai
x-pola-category: agent-engineering
x-pola-published: 2026-12-23
---

# Overview
OpenAI「Research acceleration: The jagged frontier」2026-12-23中間更新（原典確認済み）。11月版の選択指標を11月下旬まで延長したもので、自己測定である。再帰的自己改善（RSI、AIが次のAI開発を加速する過程）の指標を公開報告すべきという立場からの開示で、完全なRSI追求の意図ではないと明記。

# Key findings
- 能力指数OECI（Epoch Capabilities IndexのOpenAI版）に未公開内部モデル7件を追加。最高スコアは2025年に約9点、2026年に約22点上昇したとOpenAIは主張。自社指数であり、外部指数（Epoch）では伸びはやや小さいとの二次分析がある。内部モデルは社内部署・初回評価時点で日付付けされるため、公開モデルとの単純比較はできない。
- 11月下旬の4週間で、実験者1人あたりの記録実験数は2025年基準の2.83倍（10月18日までの4週間は1.68倍）。
- 10月18日〜11月24日の28日間比較で、研究者1人あたり中央値の日次API換算支出は44%減、混合トークン使用量は3%増。安価でトークン効率の良いモデルへの移行等が要因。対話的利用のみで、自動研究フリートの推論は含まない（11月下旬時点では対話利用より大幅に小さいが増加見込み）。
- 11月版の要点（2〜4時間タスクの自律成功率が3月の23%から10月の46%へ、4〜8時間は13%から35%へ。ただし訓練監視79%・訓練起動35%・推論基盤コード25%とまだら）は据え置き。

# Implications for agent development
- 支出額は能力・利用量の代理指標にならない。価格低下とトークン効率で支出と実作業量が逆向きに動く。自分の環境でもコストと作業量（トークン・時間・成果）を分けて記録する。
- 自己測定の指数は方法変更で過去値も変わる。版と方法を固定し、外部指数と並べて読む。実験数の増加自体は研究進展を意味しないとOpenAI自身が留保している。

# Relations
- [エージェント工学まとめ](summary.md)
- [Anthropic: AIがAI研究をどう変えているか](20261221_anthropic-how-ai-changing-research.md)

# Citations
- OpenAI, "Research acceleration: The jagged frontier", 2026-12-23更新。原典確認済み（2026-12-25）。

