---
type: Evaluation Note
title: "Meta PSIVal: 長期ホライズンの個人エージェント評価"
description: "数週間〜数か月の模擬世界で個人エージェントを測るMetaの自己評価。最良モデルでも平均合格率27.6%、失敗主因は計算ミスではなく判断だった。"
tags: [evaluation, meta, long-horizon, agent]
status: stable
stale_after: 2027-01-13T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-13T09:00:00+09:00 }
verified: []
sources:
  - id: blog
    resource: https://research.meta.ai/blog/psival
    title: "PSIVal: Measuring Personal Superintelligence Over Long Horizons"
    author: Meta
    last_modified: 2026-12-11
x-pola-company: meta
x-pola-category: safety-evaluation
x-pola-published: 2026-12-11
---

# Overview
Metaは2026年12月11日にPSIValを発表した。単発タスクではなく、数週間〜数か月のシミュレーション世界（37シナリオ、共有クロック上のイベント駆動で推論時間も時計を進める、部分観測の模擬ステークホルダー）で個人エージェントを評価する「North Star」評価である。採点は単一の較正済みユーティリティ（タスク完了、快適性・エネルギー等、ユーザーの注意と計算コスト、信頼境界はハード制約）で行う。シナリオ・採点器・ログ・作成過程はMeta社内の学習チームにも非公開（strictly held out）で、シミュレーション気づき（eval awareness）の監査も各ランで実施すると明記された。

# Key findings
- Muse 5モデル×各5ロールアウト、256K文脈。Muse Wonder Full (max) は平均合格率27.6%、Pass@5 51.4%、Pass^5 5.4%、約23ドル/ロールアウト。Muse Wonder 17.8%（約20ドル）、Muse Spark 1.3 (max) 16.8%（約13ドル）、Muse Ember 1.1 10.9%（約0.25ドル、Ember 1.0の8.1%・約0.40ドルより高精度・低コスト）。いずれも公式ブログの自己評価数値である。
- 256K文脈でも平均1〜4回、最大38回の文脈圧縮が発生した。週次計算予算5/10/25ドルのサブスクリプション条件も評価された。
- 失敗の主因は計算・検索のミスではなく判断だった（他者の決定権を侵す、予算の早期消費、過去の指示の未確認、フォローアップの脱落）。
- Meta自己評価のみで他社モデルは未評価、シナリオ非公開のため独立再現はできない。公式も「実世界の安全性・信頼性を示すものではない」と注記する。

# Implications for agent development
- 長期タスク評価では「推論時間も世界の時計を進める」「注意と計算コストを効用に入れる」「信頼境界は罰則ではなくハード制約」という設計が転用できる。
- Pass@kとPass^k（全試行成功）の差が大きい。単発成功率ではなく再現性で運用可否を判断する。
- held-out評価は汚染対策として有効だが、独立検証可能性と引き換えになる。自己評価であることを明記して読む。

# Relations
- [安全性評価まとめ](summary.md)
- [Mini-Frontier-Lab](../agent-engineering/20261206_meta-mini-frontier-lab.md)
- [GPT-6.3 Astraシステムカード](20261211_gpt-6-3-astra-system-card.md)

# Citations
- Meta, "PSIVal: Measuring Personal Superintelligence Over Long Horizons", 2026-12-11. https://research.meta.ai/blog/psival
