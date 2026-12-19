---
type: Benchmark Note
title: "Meta: Mini-Frontier-Lab"
description: "エージェントに実際のLLM学習・開発作業をさせるベンチマークで、最良のエージェントでも専門家基準への到達は3.4%だった。"
resource: https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf
tags: [benchmark, agent-engineering, meta, rsi]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: mini-frontier-lab
    resource: https://mini-frontier-lab.ai/paper/mini-frontier-lab.pdf
    title: "Mini-Frontier-Lab"
    author: Meta FAIR et al.
    last_modified: 2026-12-06
x-pola-company: meta
x-pola-category: agent-engineering
x-pola-published: 2026-12-06
---

# Overview
Meta FAIRと大学の共同研究Mini-Frontier-Lab（2026年12月6日）は、事前学習からRL、エージェント開発まで29の長期・開放型タスクを、8GPUノードで3〜14時間かけて実行させるベンチマークである。

# Key findings
- 8つのフロンティアエージェント、464試行、約3,390エージェント時間で、専門家基準への到達率は最良でも3.4%（pass@1）だった。
- 54時間のfull-loop（事前学習→中間学習→SFT→RL→選好調整）では、7エージェント中5つが動作するチャットモデルを作ったが、実務的なエージェント課題は解けなかった。
- エージェントは方針転換より最初の案の再実行を約5倍多く選んだ。

# Implications for agent development
- 長時間タスクには、一定回数の失敗で方針転換を強制する戦略リセットのチェックポイントを入れる。
- 「動くものができた」と「使える品質に達した」を分けて評価する。成果物の引き継ぎ（chain-of-environments）で品質を測る。
- 自己改善（RSI）の主張は、部分的な進捗と完全なループの達成を分けて読む。

# Relations
- [エージェント工学まとめ](summary.md)
- [開発環境ベースライン](../dev-environment/20261212_dev-environment-baseline-v1.md)

# Citations
- Zhu et al., "Mini-Frontier-Lab", arXiv:2612.17333（投稿2026-12-10 18:59 UTC＝12月11日03:59 JST。2026-12-13に投稿日を確認、内容は本書の既収録範囲と同一）。 https://arxiv.org/abs/2612.17333
