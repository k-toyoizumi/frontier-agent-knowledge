---
type: Safety Evaluation Note
title: "Anthropic AI R&Dリスク更新（2026年12月）"
description: "自動化AI R&Dの破滅的リスクがlowからuncertainへ。AECI傾き2.17倍と生産投入可能な自律改善の初事例、事前学習延期が根拠。"
tags: [safety, anthropic, ai-rd, rsp]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T09:00:00+09:00 }
verified: []
sources:
  - id: aird
    resource: https://www.anthropic.com/dec-2026-aird-risk-update
    title: "AI R&D Risk Update: December 2026"
    author: Anthropic
    last_modified: 2026-12-10
  - id: announce
    resource: https://www.anthropic.com/news/risk-report-updates
    title: "Updating the alignment and AI R&D risk assessments"
    author: Anthropic
    last_modified: 2026-12-10
x-pola-company: anthropic
x-pola-category: safety-evaluation
x-pola-published: 2026-12-10
---

# Overview
Anthropicは2026年12月10日、8月Risk Reportの更新として自動化AI R&D（モデルが後継を訓練する経路）の破滅的リスク評価を「low」から「uncertain」へ引き上げた。「uncertain」はlowと自信を持って言えないという意味で、medium/highは過大だと同社は述べる。RSPの「主要領域における自動化R&D」閾値は、完全代替ではなくシナリオ(2)劇的加速で超過したと判定された。自己評価であり、閾値証拠の一部は秘匿されているため公開検証は限られる。

# Key findings
- AECI（Anthropic拡張のEpoch指数、公開ECIと比較不可）の傾きは2.17倍（95%CI 1.74〜2.67）。2025年10月頃の屈曲前は約15点/年、以降約33点/年。感度分析では旧方式1.9倍、computer-use込み約1.5〜1.6倍で、信頼区間は2倍未満を含む。
- シナリオ(2)は全体加速2倍以上とAIによる2倍以上の速度向上の両方を要する。後者は反実仮想で直接観測できない。初期加速は主に非AI要因、継続はAI要因が大きいと帰属された。
- モデルが着想から実装・検証まで自律的に行い生産投入できた改善の初事例が報告された。完全な再帰的自己改善（後継を全自律構築）ではないと明記される。
- 中心理由の一つはセキュリティであり、最も洗練された攻撃者による重み窃取を止められるフロンティア開発者はいないとAnthropicは主張する。
- 対応として次期事前学習を少なくとも6週間延期（1月まで）、新フロンティアモデルの能力研究利用前に14日待機を試行、RLと内部配備前にRSO承認を要求する。

# Verification status
原典PDFと発表ページを2026-12-12に直接確認した。数値はAnthropic自己評価の条件付きであり、METRの独立報告2本は未完成で見解が分かれる可能性が予告されている。

# Implications for agent development
- 学習・評価パイプラインを変更できるエージェントは、将来モデルへの影響経路として最優先の監視対象になる。
- 加速の帰属は反実仮想に依存する。自環境でも「AIなしならどうだったか」を分けた計測なしに速度倍率を断定しない。

# Relations
- [安全性評価まとめ](summary.md)
- [Model 7アライメントリスク更新](20261210_anthropic-model-7-risk-update.md)
- [再帰的自己改善ワーキングペーパー](../essays-and-philosophy/20261210_anthropic-rsi-working-paper.md)

# Citations
- Anthropic, "AI R&D Risk Update: December 2026", 2026-12-10. https://www.anthropic.com/dec-2026-aird-risk-update
- Anthropic, "Updating the alignment and AI R&D risk assessments from our August Risk Report", 2026-12-10. https://www.anthropic.com/news/risk-report-updates
