---
type: Technical Report Note
title: "OpenAI math 12月12日追加分と拡張リーマン予想のLean検証（検証詳細は二次情報）"
description: "openai/mathへ12原稿を追加。拡張リーマン予想・abc・Schanuelの主張にLean形式化が付き、外部の数学者2名のカーネル再検証が全通過と報じられるが、定式化の忠実性は未検証。"
tags: [openai, mathematics, lean, formal-verification, models-and-training]
status: draft
stale_after: 2027-01-14T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-14T08:35:00+09:00 }
verified: []
sources:
  - id: primary-repo
    resource: https://github.com/openai/math
    title: "openai/math repository"
    author: OpenAI
    last_modified: 2026-12-12
  - id: secondary-verification
    resource: https://tsnmedia.org/sutherland-openai-lean-checks/
    title: "OpenAI Lean Checks by MIT's Sutherland (secondary)"
    author: TSN (secondary)
    last_modified: 2026-12-13
x-pola-company: openai
x-pola-category: models-and-training
x-pola-published: 2026-12-12
---

# Overview
OpenAIは2026年12月12日、公開リポジトリ `openai/math` へ12原稿（12月11日付、family 382–384）を追加した。リポジトリは、未公表の内部モデルが生成した原稿を「整った学術論文ではなく生の研究データ」と位置づけ、カタログは748原稿・379 family、最上位結果の約42%がLeanで形式化されていると説明する。目玉は、すべての数体についてデデキント・ゼータ関数の非自明零点が臨界線上にあるという拡張リーマン予想（有理数体の場合が通常のリーマン予想）の145ページ原稿である。

# Key findings
- 3 familyは超越数論（Schanuel予想とそのp進版等）、ディオファントス問題（明示的abc bound、実効Vojta、Zilber–Pink等）、拡張リーマン予想（Dirichlet L関数、Hecke/Artin L関数の零点・極の位置を含む）に分かれ、LeanのComparator課題27件が付くと報じられる。
- MITのAndrew Sutherlandは12月12日21:00 UTC時点で、拡張リーマン予想分（1,081モジュール、199,784行、Mathlibのみに依存）について「all pass」と公表したと二次報道が伝える。ネットワークなしサンドボックスでLeanカーネルとlean4leanによる全モジュール再検証、外部カーネル（nanoda、con-ron、con-leche、paranoid build）でも通過し、依存公理は標準の3つ（propext、Classical.choice、Quot.sound）のみとされる。WaterlooのMichael Rubinsteinも独立に同様の全通過を報告したとされる。
- abc分は4課題中3つが全通過、Schanuel分は12日夜時点で実行中だったと報じられる。二次報道間で「2,008モジュール全通過」という要約と「abcは3/4」という詳細が食い違うため、数値は原典確認まで確定しない。
- 検証の限界は検証者自身が明記している。カーネル検証が保証するのは「OpenAIの課題ファイルに書かれたLean命題が証明されている」ことであり、その命題が論文の主張（通常の数学の意味での拡張リーマン予想）と一致するかは別問題で、人間の数学者による定式化の監査が残る。原稿は査読前であり、主張はOpenAIの主張である。

# Follow-up (2026-12-15)
- 12月14日付の原稿4件が12月15日に追加され、Beal予想（x^i+y^j=z^k、指数3以上なら共通素因数を持つ）の45ページ原稿とLean形式化が含まれる。等指数の場合はフェルマーの最終定理の新証明になると主張する。論文の議論とLeanの議論は別経路であり、Lean側はGoogle DeepMindのFormal Conjecturesと同じ定式化を使うと二次報道が伝える。Sutherlandが12月15日にLean側の全チェック通過を報告したとされるが、論文側は人間の査読が残り、賞の対象になるには査読誌掲載等が必要である。主張はOpenAIの主張であり、確定した定理として扱わない。

# Verification status
リポジトリの存在と位置づけは原典で確認した。追加分の内訳と外部検証の詳細は二次報道によるため `draft` とし、Sutherland/Rubinsteinの一次ページとリポジトリhistoryの直接確認で解除する。

# Implications for agent development
- 「機械検証済み」は検証対象の定式化まで含めて初めて意味を持つ。エージェントの成果物でも、テストが通ることと、テストが要求仕様を正しく表していることは分けて監査する。
- 生成側（内部モデル）と検証側（独立カーネル、外部検証者）を分離し、検証環境をネットワークなし・依存固定（pristine Mathlib）にする構成は、エージェント成果物の受け入れ検査の雛形になる。
- 大きな主張ほど、主張・形式化・検証の三層を分けて報告し、どの層まで確認済みかを明示する。

# Relations
- [モデルと学習まとめ](summary.md)
- [GPT-6.3 Astra](20261211_gpt-6-3-astra.md)

# Citations
- openai/math repository, OpenAI, checked 2026-12-14.
- OpenAI Lean Checks by MIT's Sutherland, TSN, 2026-12-13 (secondary).
