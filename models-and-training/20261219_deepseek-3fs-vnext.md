---
type: Technical Report Note
title: "DeepSeek 3FS vnext: 約100PiBのKVキャッシュ基盤"
description: "3FS vnext（MIT）と15ページのシステム論文。300ノード・約100PiB SSDのKVキャッシュ、ヒット率V4-Flash 95.0%/V4-Pro 97.6%（自社本番測定、独立検証なし）。"
tags: [deepseek, 3fs, kv-cache, inference, storage]
status: stable
stale_after: 2027-03-21T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-21T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://aifrontierpost.com/articles/deepseek-3fs-vnext-exbibyte-kvcache-dec19/
    title: "DeepSeek opens the storage behind 100 trillion tokens a day: 3FS vnext and a 100-petabyte KV cache"
    author: AI Frontier Post
    last_modified: 2026-12-19
x-pola-company: deepseek
x-pola-category: models-and-training
x-pola-published: 2026-12-19
---

# Overview
DeepSeekは2026年12月18〜19日に分散ファイルシステム3FSのvnextブランチ（MIT）と15ページのシステム論文を公開したと複数二次情報が一致して伝える。原典リポジトリ本文は本収集では直接取得できていないため、数値は二次経由の自社報告として扱う。

# Key findings
- vnextの追加は消去符号（erasure coding、本番キャッシュは10+2、ディスク利用率95%超と主張）と、ファイル経由でなくchunk APIで直接アクセスする専用KVCacheクライアント。
- 専用300ノード・約100PiB SSDのKVキャッシュ層。読み平均6.3TiB/s・ピーク10.8TiB/s、書き平均530GiB/s、読みレイテンシ中央値14.7msと報告。
- 1週間のヒット率はDeepSeek-V4-Flash 95.0%、V4-Pro 97.6%。保持期間はAPIで少なくとも2.7日、チャットで7.7日と報告。
- 全数値はDeepSeekの本番内部測定で、独立再現・監査はない。RDMA・FoundationDB・現代的SSD前提の参照アーキテクチャであり、小規模環境への即導入物ではない。

# Verification status
2026-12-22再確認: 公式リポジトリdeepseek-ai/3FS vnextとシステム論文を確認したとする複数二次情報で、100PiB・6.3/10.8TiB/s・ヒット率等の数値が一致したためdraft解除。全数値はDeepSeek本番測定で独立検証なしの留保を維持する。

# Implications for agent development
- 長文脈エージェントのコストは、モデル性能だけでなくKVキャッシュの保持期間とヒット率で決まる。プロンプトの安定した前置部（システム指示・スキル）を保つ設計がキャッシュ経済に直結する。
- キャッシュはメモリでなくSSD層へ降ろせる。ただし遅延と一貫性の条件を自環境で測ること。

# Relations
- [モデルと学習まとめ](summary.md)
- [DeepSeek-V4.1-Flash-1214](20261214_deepseek-v4-1-flash-1214.md)

# Citations
- AI Frontier Post, "DeepSeek opens the storage behind 100 trillion tokens a day: 3FS vnext and a 100-petabyte KV cache", 2026-12-19. https://aifrontierpost.com/articles/deepseek-3fs-vnext-exbibyte-kvcache-dec19/
