---
type: Standard Note
title: "Skills over MCP: ツールと一緒に手順を配る"
description: "MCPサーバーがツールと並んでスキルを公開できるようになり、スキル内容は信頼できない入力として扱われる。"
tags: [mcp, skills, anthropic]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:35:00+09:00 }
verified: []
sources:
  - id: skills-over-mcp
    resource: https://www.anthropic.com/news
    title: "MCP servers can now ship skills, run tasks, and more with Claude"
    author: Anthropic
    last_modified: 2026-11-24
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-11-24
---

# Overview
Anthropicは2026年11月24日に、MCPサーバーがツールと一緒にスキル（作業手順）を配布できる仕組みを発表した。Skills over MCPは公開ベータ、TasksとElicitationは一般提供とされた。

# Key findings
- サーバーは拡張を宣言し、`skills/list` で提供スキルを説明し、`skills/get` で取得する。ファイル実体は通常の `resources/read` で読まれ、各スキルはSHA-256ダイジェストとサイズを含むマニフェストを持つ。
- 仕様はスキル内容を信頼できない入力として扱い、ファイルが変わると以前の承認は失効する。
- Elicitationにより、支出や削除のような操作の前に、ツール側がフォームやリンク経由で人へ入力を求められる。
- スキルはサーバーが配信する指示であり、実行はエージェント側でユーザーの承認のもとに行われる。

# Implications for agent development
- ツールの提供者が「正しい使い方」も一緒に配れるため、ツール固有の手順をクライアント側に複製する負担が減る。
- 一方で、外部サーバー由来の指示がモデルへ入る経路が増える。承認、ハッシュ検証、権限範囲の確認を必須にする。
- アカウントや組織に合わせたスキル配布が可能になるが、キャッシュ寿命と失効の扱いを設計する必要がある。

# Relations
- [エージェント標準化まとめ](summary.md)
- [MCP仕様 2026-07-28](20260728_mcp-specification-stateless.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- Anthropic, "MCP servers can now ship skills, run tasks, and more with Claude", 2026-11-24.
