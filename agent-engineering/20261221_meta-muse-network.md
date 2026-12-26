---
type: Technical Report Note
title: "Meta Muse Network: 個人エージェント同士の協調と共有スペース"
description: "2026-12-21発表。信頼する相手のMuse同士が日程・旅行・プロジェクトを調整。VM間暗号化と主張、WhatsApp対応予定。"
tags: [frontier, 2026-12]
status: stable
stale_after: 2027-03-22T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-22T08:35:00+09:00 }
verified: []
sources:
  - id: primary-reporting
    resource: https://thecircuitry.to/article/meta-launches-muse-network-so-ai-agents-can-coordinate-plans-mxxqf7bm
    title: "Meta launches Muse Network"
    last_modified: 2026-12-21
x-pola-company: meta
x-pola-category: agent-engineering
x-pola-published: 2026-12-21
---

# Overview
Metaは2026年12月21日、個人エージェントMuse同士が信頼する相手と協調するMuse Networkと共有スペースを発表した。Muse提供地域で展開、WhatsApp内対応は予定（日程未公表）。製品発表であり技術レポートではないため、主張はMeta帰属で扱う。

# Key findings
- 各自のMuse・好み・文脈を保ちながら、カレンダー比較、情報中継、フォローアップを背景で調整。Networkタブまたは招待依頼から開始。
- 中間にメッセージングサービスを置かずVM間で暗号化するとMetaは主張。バグバウンティ対象に同日追加。
- 共有スペースで買い物リストや旅行計画等の小アプリを共有可能に。

# Implications for agent development
- エージェント間連携の実運用例。A2A等の標準採用は確認できず、独自プロトコルか標準準拠かは未確認として分ける。
- 共有範囲の最小化（何を相手エージェントへ渡すか）と同意・取消しが設計の要。憲章v2の「非プリンシパル指示は情報」と対で読む。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- Meta 2026-12-21発表を伝える複数報道。
