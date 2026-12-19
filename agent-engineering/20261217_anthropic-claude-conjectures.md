---
type: Engineering Note
title: "Anthropic Claude Conjectures: 数千のエージェントによる生物学の候補発見と検証への資金付け"
description: "数千のClaudeエージェントが公開ゲノム・タンパク質データを探索し数万の候補から数百件を選定して公開。最大1億ドルの検証助成、mgdb MCPコネクタ公開、VIA-align OSS化。"
tags: [anthropic, multi-agent, science, mcp, agent-engineering]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://www.anthropic.com/conjectures
    title: "Introducing Claude Conjectures"
    author: Anthropic
    last_modified: 2026-12-17
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-17
---

# Overview
Anthropicは2026年12月17日、Claude Conjecturesを発表した。過去2か月、分子生物学チームが数千のClaudeエージェントのチームと公開ゲノム・タンパク質構造データを分析し、数万の候補発見から選定した数百件を、根拠と追試の提案付きで公開カタログとして共有する。あわせて、外部研究者が実験で検証するための最大1億ドルの助成プログラム、タンパク質・DNAデータベースmgdbの公開MCPコネクタ、タンパク質構造アライメントのオープンソースツールVIA-alignを公開した。

# Key findings
- エージェント編成: 高水準の指示（「生物学の理解を変える、または新しい道具の手がかりになる、新規・異常・前例のないものを探せ」）だけを与え、エージェントが自ら組織化し、一部が調整役、一部が短期の専門役を担った。多くの探索は発表時点でも継続中とされる。
- 検証パイプライン: 候補を見つけたエージェントとは別に、批判するエージェント、公開文献で新規性と根拠を評価するエージェント、分析を再現するエージェント、重要度を採点するエージェントが続き、基準を通った候補だけが科学チームの監視するフォーラムへ投稿される。人間の科学者が関与して磨いたものが「conjecture（実験未確認だが強い根拠のある主張）」になる。
- 手法: 「genome gazing」は最大64,000文字の生DNA配列だけを渡し専門ソフトなしにパターンを指摘させる手法で、配列だけから構造や機能を言い当てることが増えているとAnthropicは主張する。mgdbは数十億のタンパク質と周辺DNAを引ける社内DBで、公開版がClaude用コネクタとして提供された。
- 自社ラボでの予備的裏付けは4件（RNA誘導DNA切断酵素の新ファミリーFRIDGE等）。残りは未確認であり、誤りや既知の再発見も含まれうると明記される。助成は候補の生成ではなく実験検証に資金を付ける設計である。

# Implications for agent development
- 生成と検証の分離をエージェント編成そのものに組み込む: 発見役、批判役、再現役、採点役を分け、人間は最終選定と反論に集中する。これはコード生成とレビューの分離と同じ構造の科学版である。
- 候補生成が安くなると律速は検証になる。成果物の受け入れ検査（実験、テスト、再現）に予算と人員を寄せる設計が要る。
- 社内データ基盤をMCPコネクタとして公開する形は、エージェントの探索範囲を道具側で広げる標準的な配布方法になりつつある。公開範囲と権限の切り分けが前提になる。

# Relations
- [エージェント工学まとめ](summary.md)
- [Anthropic: エージェントチームの拡大](20261215_anthropic-scaling-agents.md)
- [Anthropic Claude Codeベストプラクティスの再考](20261217_anthropic-claude-code-best-practices.md)

# Citations
- Introducing Claude Conjectures, Anthropic, 2026-12-17, checked 2026-12-18. https://www.anthropic.com/conjectures
