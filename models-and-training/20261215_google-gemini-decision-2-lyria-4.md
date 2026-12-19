---
type: Model Release
title: "Google: Gemini Decision 2とLyria 4"
description: "判定専用モデルDecision 2（AA Decision Index 79、120–170ms）と、編集可能な音楽モデルLyria 4を2026-12-15に公開。"
tags: [google, gemini, decision-model, lyria]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: google
    resource: https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
    title: "Gemini Decision 2: A frontier decision model"
    author: Google DeepMind
    last_modified: 2026-12-15
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-15
---

# Overview
Google DeepMindが2026年12月15日に公開した2モデル。Gemini Decision 2はテキスト生成ではなく選択肢ごとの確率・判定を返す判定専用モデルで、テキスト・画像・音声・動画・PDFにネイティブ対応する。Lyria 4は曲の構成計画を先に作り、区間や楽器単位で編集できる音楽生成モデルで、モデルカードも同日更新された。

# Key findings
- Decision 2はArtificial Analysis Decision Indexで79点、前世代から13点向上し首位タイとGoogleは主張。API遅延120–170ms、入力100万トークンあたり0.10ドル、出力は無料。独立評価機関の指数だが、発表時点の数値はGoogle提示であり条件の詳細は原典表で要確認。
- 256K長文脈、多段階推論、ルーブリック採点、多言語、マルチモーダルで改善が大きいとされる。Decisions APIでは先月開始以来300億件超の判定が処理されたとGoogleは述べる。
- Lyria 4は45秒〜5分の曲を区間構成（イントロ〜アウトロ、テンポ、楽器、歌詞）から生成し、区間・ステム単位の編集が可能。生成・編集物にはSynthID透かしが入る。ベンチマーク数値は公表されておらず、品質主張は自己申告と早期利用者の声に基づく。
- Lyria RealTimeとLive Music APIは同日に終了し、自動移行はないと開発者文書が示す（二次確認）。

# Verification status
Decision 2の公式発表を検索抜粋と公式URLで2026-12-16に確認した。Lyria 4はDeepMind公式一覧とモデルカード更新日を確認し、詳細は二次報道で補った。

# Implications for agent development
- 判定専用モデルは、監視・分類・ルーティングのような「生成不要な判断」を安く速く担える。METRの監視可能性研究と合わせ、監視役の専用化が現実的になる。
- 生成物の透かしと編集単位の明示は、来歴管理の既定として参考になる。

# Relations
- [モデルと学習まとめ](summary.md)
- [Gemini Decision 1](../agent-engineering/20261111_gemini-decision-1.md)

# Citations
- Google DeepMind, "Gemini Decision 2: A frontier decision model", 2026-12-15. https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-decision-2/
