---
type: Agent Engineering
title: "Anthropic: エージェントチーム拡大の実証"
description: "社内では同時稼働約4.3万エージェント対従業員約5,300人。チーム拡大は主に速度を買い、team scaling factorは多くのタスクで0〜1。"
tags: [anthropic, multi-agent, scaling, agent-teams]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: anthropic
    resource: https://www.anthropic.com/institute/scaling-agents
    title: "Evidence from scaling agents at Anthropic"
    author: Anthropic Institute
    last_modified: 2026-12-15
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-15
---

# Overview
Anthropic Instituteの報告（2026年12月15日頃公開、原典確認2026-12-16）。2026年3〜10月の社内利用データと、AI R&D・工学・数学・科学を模した統制実験を組み合わせた自己報告である。

# Key findings
- 2026年10月時点で最も使われる社内基盤に同時稼働約43,000エージェント、従業員約5,300人。10体以上のチームで働く割合は3月の1%から10月の72%へ。
- 人の1週間以上に相当する仕事が出力の約4%（3月）から約70%（10月）へ。仕様が曖昧なオープンエンド課題は成功セッションの5%から41%へ（いずれもClaudeによる推定で、自己評価の限界あり）。
- 統制実験では大きなチームの主利点は速度である。学習ステップ高速化では3時間で20体チーム約1.9倍対5体約1.5倍、20体は5体の最終値に約半分の時間で到達。時間をかければ小チームも追いつく。
- team scaling factor（チーム拡大でどれだけ速くなるかの指数。0で無効、1で線形）はこの例で約0.5、多くのタスクで0〜1。抗体設計の模擬では100体が10体の予測品質に約半分の時間で到達。
- 失敗例も明記: 官僚的手続きを自ら増やし1日61,435回の許可要求と paperwork 担当11体追加。通信量とコード量は生産性を過大表示しうる。

# Verification status
原典を2026-12-16に確認した（後半の詳細表は未読）。数値はAnthropicの自己測定であり、独立検証はない。

# Implications for agent development
- 並列化は品質の上限ではなく到達時間を買う手段として設計し、コスト（計算量）対速度で評価する。直列依存が多いタスクでは拡大効果は小さい。
- チーム拡大には調整コストと手続き増殖の監視（許可要求数、通信量あたりの成果）が要る。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- Anthropic Institute, "Evidence from scaling agents at Anthropic", 2026-12. https://www.anthropic.com/institute/scaling-agents
