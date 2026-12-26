---
type: Research Note
title: "Meta Code Proof For Everybody：Leanでコード証明を機械検証"
description: "2026-12-14発表。Hoare論理をLeanへ埋め込むLHL、ProofCert、code-proofスキルを公開。証明は仕様と意味論の範囲でのみ有効。"
tags: [meta, formal-verification, lean, hoare-logic, skill]
status: stable
stale_after: 2027-01-15T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-15T08:35:00+09:00 }
verified: []
sources:
  - id: meta
    resource: https://research.meta.ai/blog/code-proof-for-everybody
    title: "Code Proof For Everybody"
    author: Meta
    last_modified: 2026-12-14
x-pola-company: meta
x-pola-category: agent-engineering
x-pola-published: 2026-12-14
---

# Overview
Metaは2026年12月14日、「Code Proof For Everybody」を発表した。AIが証明の候補を探し、Lean証明支援系が機械的に検証する構成で、テストでは示せない「全入力で性質が成り立つ」保証を目指す。Leanified Hoare Logic（LHL、Hoare論理の最小埋め込み）、C向け検証器ProofCert、実務向けのcode-proofエージェントスキルを公開したとされる。

# Key findings
- 3方式: Cert（CompCertのC意味論＋ProofCert、逐次Cのみ・並行性は開発中）、Flight（LLMがプログラム意味論をその場生成しコンパイラ適合テストで検証、14言語）、Breeze（プログラムをLHLへ直接写像し高速にバグ探し）。
- 実例として、Apache 2.4.51の経路探索パッチ（CVE-2021-41773/42013）が全リクエスト経路で成り立つ証明を、Muse Code＋Muse Wonder Fullで構築しLeanで検証したとMetaは主張する（シンボリックリンク等のファイルシステム挙動は対象外）。
- 内部適用では約62k行のC++を約252k行のLeanへ変換し、重大なバグを含む多数を発見したとされる（自己申告）。
- 限界の明記: 証明は形式意味論と仕様の範囲でのみ有効で、意味論・仕様自体の誤りは人間レビューとテストが要る。

# Verification status
2026-12-23にMeta公式ブログ原典全文を取得してdraft解除。LHL、Cert/Flight/Breeze、Apache 2.4.51の証明範囲、Flightの約62k行C++→約252k行Leanと重大バグ発見、code-proofスキル公開はいずれも原典で確認した。

# Implications for agent development
- 生成と検証を分ける設計（LLMが候補、決定的な検証器が判定）は、コード生成だけでなく設定変更や要約の忠実性検証にも転用できる。
- スキルとして証明手順を配る形は、Agent Skillsの実務例として参考になる。

# Relations
- [エージェント工学まとめ](summary.md)

# Citations
- Meta, "Code Proof For Everybody", 2026-12-14. https://research.meta.ai/blog/code-proof-for-everybody
