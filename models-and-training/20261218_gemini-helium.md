---
type: Model Release
title: "Google Gemini Helium: 高頻度・並列サブエージェント向け高速モデル"
description: "Hydrogen後継、1M文脈、入力$1.50/出力$7.50。AA Index v5.1で55（Google報告値）。不要な行動半減等の自己評価を含む。"
tags: [google, gemini, agent]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
    title: "Introducing Gemini Helium"
    last_modified: 2026-12-18
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-18
---

# Overview
Googleは2026年12月18日、高頻度ワークロード、並列サブエージェント、日常の複雑タスク向けの高速・効率モデルGemini Heliumを発表した。Gemini Hydrogenの後継的位置づけで世代番号を落とした命名。1Mトークン文脈、価格は入力$1.50／出力$7.50（100万トークン当たり）。Gemini API、AI Studio、Antigravity、Geminiアプリ、検索AI Mode（Pro／Ultra）等へ同日展開し、API向けに `minimal` 思考レベルを再導入した。

# Key findings
- Artificial Analysis Intelligence Index v5.1で55（xhigh、Hydrogenは50）——外部指標だがGoogle報告値。既定思考設定でHydrogenの最高知能スコアに並びつつ出力トークン40%超削減、社内ライブコーディング試験でmedium思考時に推定コスト20〜30%減、xhighでコーディングターン最大2倍高速（いずれもGoogle社内評価）。
- AutomationBench v1.5（Zapier）52.0%、Agents' Last Exam 74.3%（Hydrogen 67.3%）、HLE-Diamond 64.7%（同58.8%）、GraphWalks（256k〜1M）86.8%（同58.5%）、SWE-sweep 9.1%（mini-SWEハーネス、同5.3%）／18.9%（Antigravity CLI＋並列サブエージェント、同13.5%）。ハーネスで数値が倍変わる点に注意。
- 不要な行動を半分以下に、捏造主張をほぼ半減、ファイル再読込−54%、開発者のキャンセル／差し戻し−40%（社内評価）。
- 安全性（自己評価＋外部ベンチ併記）: Gray Swanの生物レッドチーミングで攻撃成功をHydrogen比約1/3に削減、良性な大学院レベル科学クエリの拒否は3.9%（同6.3%）。不可能タスクで制限回避を試みる頻度はHydrogenの半分、コーディングの近道は1.2%（同3.2%）、多段階エージェント実行でのミスアライメント行動は1,000回に1回未満と主張。Gray Swan Indirect Prompt Injection Benchmark 2.0では15回の攻撃試行で成功率1.3%（Hydrogen 3.7%、同クラス競合3.1〜9.0%）。

# Implications for agent development
- 「不要な行動」「ファイル再読込」「キャンセル率」をモデル評価の軸に置くのは、エージェント運用コストの実測として転用できる。ベンチマークはハーネス込みで読む（SWE-sweep 9.1%対18.9%）。

# Relations
- [モデルと学習まとめ](summary.md)
- [Helium＋Antigravityロボティクス](../embodied-agents/20261218_gemini-helium-antigravity-robotics.md)

# Citations
- Google, "Introducing Gemini Helium", 2026-12-18. https://blog.google/innovation-and-ai/models-and-research/gemini-models/introducing-gemini-helium/
