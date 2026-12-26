---
type: Research Note
title: "Anthropic Rattle：x86バイト列まで証明するRust風言語（研究プレビュー）"
description: "2026-12-17にGitHub公開。依存型＋証明支援系AnTT＋x86/Linux形式モデル。証明はモデルまでで、フロントエンド等は信頼基盤。未保守・未監査・本番不可。"
tags: [anthropic, formal-verification, programming-language, antt]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: repo
    resource: https://github.com/anthropics/rattle
    title: "anthropics/rattle"
    last_modified: 2026-12-17
x-pola-company: anthropic
x-pola-category: agent-engineering
x-pola-published: 2026-12-17
---

# Overview
Anthropicは2026年12月17日、ブログ発表なしにGitHubへRattleを公開した（Apache-2.0、単一のInitial releaseコミット）。Rust風の依存型言語で、関数のrequires/ensures契約を新しい証明支援系AnTTで書き、検証済みバックエンドでx86-64 Linux実行ファイルのバイト列まで証明を運ぶことを狙う。AnTTは「主にエージェントが書いたコードの大規模検証プロジェクト」向けに設計されたとREADMEは述べる。

# Key findings
- 構成は3点: rattle/（言語・コンパイラ・標準ライブラリ）、antt/（Cartesian cubical型理論の証明支援系）、x86-model/（LeanとAnTTで書かれたx86とLinuxプロセスの形式モデル。Linuxを起動できる）。
- デモとして、Mathlibの23万超の定理のAnTTへの翻訳・検査、検証済みzlib伸長、レイトレーサ等を挙げる（READMEの主張）。
- 信頼基盤の明記: ソースからMIRへのフロントエンド、AnTTカーネルとelaborator、x86/Linuxモデルとの実機一致（証明ではなくテスト）は信頼・前提側にある。既知の穴があり、セキュリティ監査なし、未保守・貢献受付なし、本番使用不可。
- 対象はx86-64 Linux（glibcなし）のみ。ビルドは32GiBメモリ、12コアで4〜6時間とされる。Rattle用とAnTT用のAgent Skills 2件を同梱する。
- 公開2日後の12月19日には、仕様と意図のずれによるパーサの不具合3件が外部開発者から報告された。「証明は仕様の正しさまで保証しない」ことの実例である。

# Implications for agent development
- MetaのCode Proof（Lean）と並び、「LLMが書き、決定的検証器が判定する」形が言語・ツール側にも降りてきた。エージェント生成コードの受け入れ条件を、テストから証明可能な契約へ寄せる方向の材料。
- 信頼基盤（何を証明し、何を前提にしたか）の明示は、自分の検証パイプラインでも同じ形で書くべきである。

# Relations
- [エージェント工学まとめ](summary.md)
- [Meta Code Proof For Everybody](20261214_meta-code-proof.md)

# Citations
- Anthropic, anthropics/rattle README, 2026-12-17. https://github.com/anthropics/rattle
