---
type: Research Note
title: "Anthropic FlashProve更新：推論証明が最大30倍高速化、セーフガード実行も証明可能に"
description: "2026-12-17更新。事前コミットしたモデルと応答の整合を暗号学的に証明する研究プロトタイプ。3,680 tok/s/H100、アーキテクチャ秘匿、セーフガード証明、256k文脈。独立監査なし。"
tags: [anthropic, provable-inference, zero-knowledge, safeguards]
status: stable
stale_after: 2027-03-20T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-20T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://www.anthropic.com/research/progress-on-flashprove
    title: "Progress on FlashProve: New features and improved efficiency"
    last_modified: 2026-12-17
x-pola-company: anthropic
x-pola-category: agent-security
x-pola-published: 2026-12-17
---

# Overview
Anthropicは2026年12月17日、11月に公開したオープンソース研究プロトタイプFlashProveの更新を発表した。FlashProveは、提供者が事前にコミット（約束として固定）したモデルの重みを明かさずに、各応答がそのモデルと整合することを暗号学的な証明として添付できる仕組みである。モデルすり替えやトークン改竄の検出、セーフガードが実際に走ったことの証明に使える可能性がある。

# Key findings
- 証明スループットは最大30倍：1kトークン要求で最大3,680 tokens/sec/H100（前回110）。アーキテクチャ秘匿版は2,900。検証は1 CPUコアで0.3〜0.6秒（1kトークン）。証明コストはvLLMのprefill比3〜5倍、秘匿版で4〜7倍とAnthropicは見積もる。
- アーキテクチャ秘匿: 専用言語で「アーキテクチャのクラス」だけを公開し、クラス内のどれかは隠す。Llama 4 MaverickとNVIDIA Nemotron 3 Superの秘匿を実証したと主張。
- セーフガード証明: 同じ専用言語で推論計算への制約を指定し、要求と応答にセーフガードが適用されたことを証明できる。
- 文脈は短文脈モード8k、長文脈モード256kまで（前回約1k）。bf16の元重みへのコミットも研究版で対応（GPU演算の厳密再現には妥協あり）。
- 形式検証済みLean検証器に加え、Aeneasで等価性を証明した高速Rust検証器を提供。暗号はBLAKE2bハッシュのみに依存し、耐量子性が「もっともらしい」とする。
- 限界の明記: 証明はトークン単位の一致ではなく、参照からの乖離スコアの上限であり、許容範囲内での出力誘導の余地が残る。独立セキュリティ監査なし、研究プロトタイプで配備計画なし。

# Implications for agent development
- 「どのモデルが、どのセーフガード付きで答えたか」を事後検証可能にする部品であり、外部評価・監査の証拠形式として将来効く可能性がある。現時点ではコスト3〜7倍が実務の壁。
- 証明が保証する範囲（乖離スコアの上限）と保証しない範囲（モデル名そのもの、タイミング等の漏洩）を分けて読む習慣は、他の検証技術にも転用できる。

# Relations
- [エージェントセキュリティまとめ](summary.md)

# Citations
- Anthropic, "Progress on FlashProve: New features and improved efficiency", 2026-12-17. https://www.anthropic.com/research/progress-on-flashprove
