---
type: Model Note
title: "CellGemma: 細胞応答予測と実験検証の閉ループ"
description: "単純ベースラインを全分割で超えることを主指標に据え、予測から選んだ候補を実際に湿式実験で検証した。"
tags: [google, gemma, ai-for-science, biology]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: cellgemma
    resource: https://blog.pebblous.ai/blog/cellgemma-cell-response-open-model/en/
    title: "CellGemma (secondary)"
    author: Secondary explanation
    last_modified: 2026-12-01
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-01
x-pola-verification: secondary-only
---

# Overview
Google DeepMindは2026年12月1日にCellGemmaを公開した。Gemma 4 E4B基盤（実効4.5B／総量8B、Apache 2.0）で、薬剤・遺伝子編集などの摂動に対する細胞の転写応答を予測する。約5億6,400万の単一細胞プロファイル（約5,000億トークン）で事前学習された。

# Key findings
- 10データセット・32の保持分割で、集団平均応答ベースライン（32.7%）を全分割で上回り、正規化回復48.9%だった。比較した既存手法の最良は31%でベースライン未満である。
- 仮想スクリーニング（19,880遺伝子＋15,000化合物）から選んだ候補を実際に5件検証し、1件が3細胞株すべてで表面抗原を上げ、うち2株でCAR-T殺傷が改善した。
- 弱みとして、ゲノム全体のROC-AUC回復は0.093でscGPTの0.408に劣る（指標による逆転）。

# Verification status
Google DeepMindブログとHugging Faceを二次解説経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 「単純ベースラインを全分割で超えるか」を主指標に据えた評価設計と、予測→湿式実験検証の閉ループが、科学向けエージェントの型になる。
- ai-for-scienceカテゴリの候補事例である。現時点では1件のため本カテゴリに置き、量が増えたら分離を検討する。

# Relations
- [モデルと学習まとめ](summary.md)

# Citations
- Google DeepMind, CellGemma, 2026-12-01 (secondary explanation checked 2026-12-12).
