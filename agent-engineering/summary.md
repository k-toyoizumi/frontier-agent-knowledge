---
type: Category Summary
title: "エージェント工学まとめ"
description: "長期タスク、マルチエージェント統治、ハーネス設計、コストと品質など、エージェントを実務で動かすための設計知識。"
tags: [agent-engineering, summary]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "./20261111_gemini-decision-1.md"
  - resource: "./20261017_deepseek-harness.md"
  - resource: "./20261210_kimi-code-tower-mode.md"
  - resource: "../models-and-training/20261118_gemini-4-neon.md"
  - resource: "../safety-evaluation/20261206_agent-harness-safety-effect.md"
  - resource: "./20261206_meta-mini-frontier-lab.md"
  - resource: "./20261209_anthropic-multi-agent-governance.md"
  - resource: "./20261204_qwen-reasoning-effort-cost.md"
  - resource: "./20261204_ai-agents-self-govern.md"
x-pola-category: agent-engineering
x-pola-published: 2026-12-12
---

# Overview
エージェント工学の現在の統合見解である。モデルの賢さに加え、統治、ハーネス、評価、コスト設計が実務性能を決める。ハーネスは能力だけでなく安全性も変える。

# Integrated view
- マルチエージェントでは、共有資源、重複、ルール増殖といった集合的失敗が起き、明文の制度設計が結果を大きく変える。自己統治実験では独立した専任陪審が乗っ取りを防ぎ、「誰が裁くか」が要になった。
- Mini-Frontier-Labでは最高のpass@1が3.4%で、方針転換より既存案の再試行が多かった。戦略リセットはこの観察からの提案で、効果の実測とは区別する。
- Gemini 4 NeonのSWE-sweepはAntigravityで39.0%、mini-SWEで12.8%と報告された。別研究では詐欺隠蔽の割合が最大46ポイント異なった。能力と安全性はそれぞれ配備予定の条件で測る。
- 判定専用モデル（Gemini Decision 1）のように、分類・判定を生成から切り離す部品化が進んでいる。
- 推論努力とモデル選択は、単価ではなくタスク完了までの総コストと成功率で評価する。

# Cross-company comparison
| 観点 | Anthropic | Google | Meta | 中国勢 |
|---|---|---|---|---|
| 貢献 | マルチエージェント統治の実験 | 自己統治実験、判定専用モデル | 実務タスクのベンチマーク | ハーネス垂直統合、Towerモード |
| 実務含意 | 書面ルールと台帳 | 独立裁定、判定部品化 | 戦略リセットを対照試験 | モデルと基盤の版を固定 |

# Open questions
- マルチエージェント統治の制度が、組織境界を越えた場合にどう働くか。
- 長期タスクの品質基準を、ハーネス間で比較可能にする方法。
- 判定専用モデルの選択肢設計を、誰がどう保守するか。

# Documents
- [マルチエージェント統治](20261209_anthropic-multi-agent-governance.md)
- [Mini-Frontier-Lab](20261206_meta-mini-frontier-lab.md)
- [推論努力と総コスト](20261204_qwen-reasoning-effort-cost.md)
- [Gemini Decision 1](20261111_gemini-decision-1.md)
- [AI Agents Can Self-Govern](20261204_ai-agents-self-govern.md)
- [DeepSeek Harness](20261017_deepseek-harness.md)
- [Kimi Code Towerモード](20261210_kimi-code-tower-mode.md)
