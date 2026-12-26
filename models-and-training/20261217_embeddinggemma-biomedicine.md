---
type: Technical Report Note
title: "Google EmbeddingGemma for Biomedicine"
description: "医療画像・臨床テキスト・単一細胞データを768次元共有空間へ写すオープン埋め込みモデル。テキストのみ270M、画像込み440M、33件中32件でベースライン超えとGoogle主張（自己評価）。"
tags: [google, gemma, embedding, biomedicine, rag]
status: stable
stale_after: 2027-03-21T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-21T08:35:00+09:00 }
verified: []
sources:
  - id: blog
    resource: https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/
    title: "Introducing EmbeddingGemma for Biomedicine"
    author: Google
    last_modified: 2026-12-17
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-17
---

# Overview
Googleは2026年12月17日にEmbeddingGemma for Biomedicineを公開した。Gemma 4アーキテクチャ基盤で、医療画像・臨床テキスト・単一細胞遺伝子発現を768次元の共有埋め込み空間へ写し、病院内など外部送信できない環境での検索・分類・RAGを狙う。

# Key findings
- モジュール構成: テキストのみ270M（重み約550MB）、テキスト+画像440M（約880MB）。統合チェックポイントは740Mで、音声エンコーダ300Mは医療適応されていない。
- 文脈8,192トークン。放射線レポートやFHIR要約を一括で埋め込めるとGoogleは主張する。
- モデルカードの主要33ベンチマーク中32件でベースライン超え、MedSigLIP比26/27、単一細胞6件全て首位と主張。いずれもGoogle自己評価で独立検証はない。
- ライセンスは標準OSSではなくHAI-DEF利用規約（二次情報）。導入時は規約確認が要る。

# Implications for agent development
- 機密データを外へ出せない領域では、小型ローカル埋め込み＋RAGが現実的な構成になる。検索品質は合成データでなく実データ分布で検証すること。

# Relations
- [モデルと学習まとめ](summary.md)
- [CellGemma](20261201_cellgemma.md)

# Citations
- Google, "Introducing EmbeddingGemma for Biomedicine", 2026-12-17. https://blog.google/innovation-and-ai/technology/health/embeddinggemma-biomed/
