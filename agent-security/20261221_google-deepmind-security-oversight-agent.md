---
type: Technical Report Note
title: "Google DeepMind: 自律エージェント向けリアルタイムセキュリティ監視"
description: "決定論的コードが大半を判定しAIは選択的に使うハイブリッド監視。AI単独監視比で攻撃成功1/4、通常作業の約99%は無中断通過（Google報告）。"
tags: [google, deepmind, agent-security, prompt-injection, monitoring]
status: stable
stale_after: 2027-03-23T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-23T08:35:00+09:00 }
verified: []
sources:
  - id: deepmind
    resource: https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
    title: "Real-time security oversight for autonomous AI agents"
    author: Google DeepMind
    last_modified: 2026-12-21
x-pola-company: google
x-pola-category: agent-security
x-pola-published: 2026-12-21
---

# Overview
Google DeepMindが2026-12-21、自律エージェントの行動を実行前に検査する組み込みセキュリティ監視エージェントの初期評価と技術ホワイトペーパーを公開した。プロンプトや出力だけでなく、多段階ワークフロー中の実際の行動（コマンド実行、リンクアクセス、ファイル操作）を対象にする。Google社内の数千万件の開発者行動を既に保護し、AntigravityのAutoモードとGeminiアプリのコード実行へ初期展開中とされる。

# Key findings
- 設計の核は「AIを選択的に使う」こと。大半の判定は決定論的コードとセキュリティツール（Open Source Insights等）が行い、解釈が要る場合だけAI推論を呼ぶ。単独のAI監視役は騙されうる、固定ルールは開かれた課題に弱い、という両方の限界への回答と位置づけられる。
- Google報告の数値: 敵対的エージェントによる直接攻撃ではAI単独監視比で攻撃成功が1/4。Gray Swan AIの第三者評価（Gemini 3.8 Flash使用エージェント）では既存セーフガード単独比でプロンプト注入成功が約1/3。協調マルチエージェントの自動レッドチームでは成功が半減。社内実運用では約99%の行動が無中断で通過。
- セッション内でファイルやデータの出所を追跡し、多段階攻撃や、誤削除のような日常的ミスも対象にする。
- 数値はGoogleの自己報告と、条件が開示された第三者評価の混合。攻撃条件の詳細はホワイトペーパー側にあり、本書ではブログ公表分のみを根拠とする。

# Implications for agent development
- 監視の既定は「決定論的コードが大半、AIは例外処理」。METRのAnthropic評価（分類器回避の容易さ）と対になる実証で、同じ結論を裏側から示す。
- 実行境界（ツール呼び出し直前）でAllow/Ask/Denyを判定し、出所追跡を文脈圧縮の外側に置く設計は、長期タスクの監視に転用できる。
- 無中断通過率（約99%）を併記する形は、監視の実用性評価の型として参考になる。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [METR: Anthropicのエージェント統制・監視の独立評価](../external-evaluation/20261222_metr-anthropic-control-assessment.md)

# Citations
- Google DeepMind, "Real-time security oversight for autonomous AI agents", 2026-12-21. https://deepmind.google/blog/bringing-real-time-security-oversight-to-ai-agents/
