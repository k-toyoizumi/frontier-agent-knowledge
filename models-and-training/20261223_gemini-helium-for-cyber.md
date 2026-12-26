---
type: Technical Report Note
title: "Google Gemini Helium for cyber: Fairwind承認アカウントへ開放"
description: "12-18発表のHeliumに防御特化版。CWE-bench v2 70.5%（Neon 70.7%に肉薄、半額と主張）、WebExploitBench再現率47.2%。価格未公表、審査制。"
tags: [google, gemini, cyber-defense, gated-access]
status: stable
stale_after: 2027-03-25T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-25T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://the-decoder.com/gemini-helium-for-cyber-is-googles-latest-ai-model-for-cyber-defense/
    title: "Gemini Helium for cyber (The Decoder)"
    last_modified: 2026-12-23
x-pola-company: google
x-pola-category: models-and-training
x-pola-published: 2026-12-23
---

# Overview
Googleは2026-12-18のGemini Helium発表記事を2026-12-23に更新し、防御特化版「Gemini Helium for cyber」をFairwind Programの承認済みアカウントへGemini for business API経由で開放した。数値はGoogle公表値で独立再現はない。cyber版の価格は未公表（通常版Heliumの単価を流用しない）。CodeMender／Wiz Red Agent経由の利用は「近日」で日付なし。

# Key findings
- CWE-bench v2（Collinear、パッチ生成Pass@1）: Helium for cyber 70.5%、Neon 70.7%、Hydrogen 68.1%、Carbon 67.3%。GoogleはNeonに肉薄する結果を半額で達成と主張。
- WebExploitBench v1.2（Web脆弱性検出の平均再現率）: 47.2%（Hydrogen 35.6%）。Gray Swan間接プロンプト注入ベンチ2.0では攻撃成功率1.3%で比較中最低とGoogleは報告。
- アクセスは審査制のまま。悪用監視ログ30日保持が必須との二次報道がある。12-18のモデルカードでは生物・サイバーの重大能力水準（CCL）を評価で排除しきれなかったとされており、今回の開放はその評価を覆すものではない。

# Implications for agent development
- 高頻度・並列サブエージェント向け高速モデルを防御タスクに充てる構成は、パッチ生成のような検証可能なタスクで費用対効果が出やすい。ただしPass@1約7割は3割の初回失敗を意味し、人間レビューとテスト実行による検証が前提。
- 審査制＋ログ保持は能力の高い防御モデルの配布形態として定着しつつある。価格未公表の間は費用比較を確定しない。

# Relations
- [モデルと学習まとめ](summary.md)
- [Google Gemini Helium](20261218_gemini-helium.md)

# Citations
- Google公式Helium記事の2026-12-23更新を伝える複数二次報道（The Decoderほか）。公式記事の直接取得は未実施のため数値はGoogle公表値として帰属する。

