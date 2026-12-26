---
type: Policy Note
title: "Anthropic: AI研究セーフガード拡大（次期Opusで事前学習研究をブロック）"
description: "2026-12-18発表。次期OpusからLLM事前学習研究を可視ブロック＋旧モデルへフォールバック。公開モデルの訓練も変え、LLM R&D能力をOpus 5.5付近に抑える。内部研究モデルは対象外。"
tags: [anthropic, safeguards, ai-rd, compute-multiplier, pace]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: primary-mirror
    resource: https://goti.dev/en/feed/2026-12-19-20-ai/ai-20261219-1e81f7a8/
    title: "Expanding our safeguards on AI research (Anthropic全文転載)"
    last_modified: 2026-12-18
  - id: cna
    resource: https://www.channelnewsasia.com/business/anthropic-expands-claude-safeguards-ai-research-6726601
    title: "Anthropic expands Claude safeguards on AI research"
    last_modified: 2026-12-18
x-pola-company: anthropic
x-pola-category: safety-evaluation
x-pola-published: 2026-12-18
---

# Overview
Anthropic共同創業者でResponsible Scaling OfficerのSam McCandlishは2026年12月18日、「Expanding our safeguards on AI research」を発表した。次期Opusモデルから、LLM事前学習（データ、トークナイザ、アーキテクチャ、オプティマイザ、スケーリング、全モデル規模）の研究支援をブロックする。ブロックは可視で、アプリでは旧Claudeへ自動フォールバックし、API開発者は同じフォールバックを選択できる。加えてClaude Fable 5.2（2026年11月）以降、公開モデルの訓練自体を変え、事前学習手法・アーキテクチャ・カーネル開発での世代ごとの上達を遅らせている。両措置の目標は、公開モデルがLLM R&DでClaude Opus 5.5を大きく超えないことである。

# Key findings
- 理由はcompute multiplier（計算乗数：同じ能力をより少ない計算で得るアルゴリズム改善）。複利で効き（半減が3つで8分の1）、アイデアなのでチップと違い拡散を止めにくい、とAnthropicは主張する。
- 対象外: 非LLMの機械学習（金融・推薦・不正検知等）、次期Opusでは大半のRLとカーネル作業。将来モデルではRL等へブロック拡大の可能性を明記。
- 全ユーザー既定適用。理由は依頼者の特定が難しいことと、発見が数時間で世界へ広がりうること。誤ブロックの可能性を認め、精度改善中とする。
- 2026年6月に不可視で応答を弱めたセーフガードについて「不可視で発動させたのは誤り」と認めた。可視ブロック＋フォールバックはその是正である。
- 訓練変更は依頼トリガーではなくモデル自体に組み込まれ、「知る範囲」を制限する。Fable 5.2は変更なし版と比べ誠実性で同等以上、幻覚・一般コーディング・従来型MLで誤差範囲内だったと自己評価を公表（数値表は図のみで本書では転記しない）。
- 内部研究モデルには制限なし。理由は、社内発見は守秘・検証・減速が可能だが、公開モデル経由の発見は制御できないという非対称性。次期大規模事前学習は少なくとも6週間延期し、新フロンティアモデルを能力研究に使う前の14日待機を試験中。60〜90日の待機と政府の停止権限を含む法制化を支持する。

# Verification status
Anthropic公式本文の全文転載と複数の独立報道で内容を確認した（2026-12-20）。anthropic.com上の正確なURLは検索で確定できなかったため、出典には全文転載と報道を置く。効果（誤ブロック率、訓練変更の実効）は次期Opus公開まで未検証であり、企業の自己申告である。

# Implications for agent development
- 「能力を意図的に伸ばさない」設計が公開モデルの既定になりうる。エージェント側は、モデル更新で特定領域だけ上達が止まる／後退する前提で、回帰テストを領域別に持つ必要がある。
- セーフガードは不可視の劣化ではなく、可視の拒否＋フォールバックが正しい形である。自分のエージェントでも、制限発動時は理由と代替経路を明示する。
- フォールバック先が旧モデルである点は、長期タスクの再現性（同じ依頼で別モデルが答える）を壊す。応答に実際に使われたモデルを記録する。

# Relations
- [安全性評価まとめ](summary.md)
- [Anthropic Model 7リスク更新](20261210_anthropic-model-7-risk-update.md)
- [AI R&Dリスク更新](20261210_anthropic-ai-rd-risk-update.md)

# Citations
- Sam McCandlish, Anthropic, "Expanding our safeguards on AI research", 2026-12-18.
