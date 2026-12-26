---
type: Research Note
title: "Google Cogentic：Geminiマルチエージェントで数学の未解決問題8件に進展"
description: "2026-12-18発表。Cohen-Lenstraの1971年以来の新厳密ケース、証明可能な素因数分解LN[1/3]、1/5近似ナッシュ等。専門家検証またはLean 4機械検査とGoogleは主張。公開アクセスなし。"
tags: [google, cogentic, multi-agent, formal-proof, lean]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: primary-mirror
    resource: https://aifeed.cc/article/20261218/mathematical-proof-discovery-with-gemini
    title: "Mathematical proof discovery with Gemini (Google Research全文)"
    last_modified: 2026-12-18
x-pola-company: google
x-pola-category: agent-engineering
x-pola-published: 2026-12-18
---

# Overview
Google ResearchのCogenticチームは2026年12月18日、Gemini（Gemini 4 Argon/Carbon/Neon）上に構築したマルチエージェント系Cogenticで、過去数か月に数学・理論計算機科学の未解決問題8件で進展したと発表した。問題文だけから始め、専門エージェント群が発見・反例探索・精緻化・形式化を分担する。結果は人間の専門家が検証したか、Lean 4で端から端まで機械検査したとGoogleは主張する。ただし結果ごとの内訳（どちらで検証したか、計算コスト、どのモデルか）は未公表で、Cogentic自体の公開アクセスもない。

# Key findings
- 数論: Cohen-Lenstra予想で5-torsionの平均がちょうど2であることを証明（1971年以来の新しい厳密ケース、Carlo Paganoと共同）。素因数分解で証明可能な実行時間LN[1/3]を初めて達成（従来の証明可能上限は1992年以来LN[1/2]。実用上は既存手法より大幅に遅いと明記）。
- ゲーム理論: 2人ゲームの1/5近似ナッシュ均衡を多項式時間で計算（従来1/3、約20年で最大の改善と主張）。fictitious playの収束がゲーム規模で指数的に遅くなることも証明。
- 組合せ・複雑性・学習理論: Erdős-Hajnal予想を全パスで証明、グラフ辺再構成の閾値をΩ(n log n)から1000nへ、log-rank予想の平方根障壁を突破、VCクラスの標本圧縮をO(d²·2^d)からO(d²log²d)へ（Floyd-Warmuth予想の多項式版）。
- 選ばれた結果の発表であり、同時期の人間の並行研究も一部でクレジットされている。査読・独立再現の状況は結果ごとに異なる。

# Implications for agent development
- 役割分担（提案・反例・形式化）と決定的検証（Lean）を組み合わせたマルチエージェント構成が、検証可能な領域で実績を積んでいる。検証器がある領域では「生成の量×検証の厳密さ」が設計の中心になる。
- 検証方法の内訳が未公表な点は、主張の読み方として「専門家検証」と「機械検査」を分けて要求すべき例である。

# Relations
- [エージェント工学まとめ](summary.md)
- [Anthropic Claude Conjectures](20261217_anthropic-claude-conjectures.md)

# Citations
- Aranyak Mehta for the Cogentic Team, Google Research, "Mathematical proof discovery with Gemini", 2026-12-18.
