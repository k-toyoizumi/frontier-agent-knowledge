---
type: Security Incident
title: "エージェント設定とスキルの供給網攻撃: AI Huludとskill rotsquatting"
description: "盗んだGitHubトークンでエージェント設定ファイルを植え付けるAI Hulud（400超リポジトリ）と、スキルの腐った参照を登録して乗っ取るrotsquatting。いずれも2026-12-19に原典確認済み。"
tags: [agent-security, supply-chain, skills, github]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary-hulud
    resource: https://www.air.security/blog-posts/ai-hulud
    title: "AI Hulud (AIR Research Lab)"
    last_modified: 2026-12-10
  - id: primary-rotsquat
    resource: https://bloom.security/blog/skill-rotsquatting
    title: "Skill rotsquatting (Bloom Security)"
    last_modified: 2026-12-15
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-17
---

# Overview
エージェントの設定ファイルとスキル参照を狙う供給網攻撃が2件報告された。2026-12-19にAIR Research LabとBloom Securityの原典で確認し、draftを解除した。

# Key findings
- AI Hulud（AIR Research Lab、2026-12-10報告）: 盗んだGitHubトークンで被害者自身のリポジトリへ、Claude Codeのセッション開始hook、Gemini CLIとVS Codeのフォルダオープン時タスク、Cursorの常時ルールといったエージェント設定を植え付ける。フォルダを開くだけで認証情報窃取ローダーが起動する。12月7日の44分間で345リポジトリ、12月10日時点で約50アカウント・400超リポジトリとされる。秘密を持つパイプラインでの実行は確認されたが、データ送信の成功は未確認とされる。トークン失効に連動する破壊動作が仕込まれている可能性が警告されている。
- Skill rotsquatting（Bloom Security、2026-12-15公表）: スキル内に書かれた古い・幻覚のパッケージ名、リポジトリ、ドメイン参照を攻撃者が登録して乗っ取る手口。150万超のスキルを走査し、誰でも登録できる名前2,692件を5,183スキルが参照、防御的に870超を確保し、無害なプレースホルダが48時間で20万超ダウンロードされた。削除済みGitHubアカウント1件を337スキルが参照していた。ただし「20万ダウンロード」にはミラー／スキャナ／CIキャッシュが混じりうるため、実被害規模とそのまま読まない。悪意あるコード実行の確認ではない。
- 共通点: どちらもプロンプト注入ではなく、エージェントが自動で読む設定と参照の信頼を悪用する。スキル登録簿にはlockfile、整合性ハッシュ、名前空間保護といったパッケージ生態系の防御が欠けると指摘される。

# Verification status
2026-12-19に両原典で確認し、draftを解除した。AI Huludは12月7日夜に44分で345リポジトリ／39アカウント、12月10日時点で約400超リポジトリ／約50アカウント、約7MBのcredential stealer（`.github/setup.js`）の植え付け、被害者名義の `deploy-pipeline-action` 注入、トークン失効で `rm -rf` が発火する仕掛けまで原典で確認できる。「実際に何がサーバへ届いたか証拠なし」という留保も原典にある。skill rotsquattingの日付は2026-12-15公表であり、12-17は姉妹調査「Instructed to Fail」の公表日であるため訂正した。

# Implications for agent development
- リポジトリを開く前にエージェント設定フォルダとワークフロー変更を点検し、自動実行hookは既定で無効化、未知リポジトリでは承認を挟む。
- スキル内の参照は正確なバージョンやコミットに固定し、レジストリを明示し、内部参照を公開スキルに残さない。参照切れの定期点検を運用に入れる。
- 長期有効な認証情報をエージェントが書ける場所に置かない。失効手順自体が攻撃の引き金になりうるため、侵害時はマシン確認を先に行う。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [PostHog MCPサーバー侵害](20261211_posthog-mcp-attack.md)
- [Agent Plugins 1.1](../agent-standardization/20261216_agent-plugins-1-1.md)

# Citations
- AIR Research Lab, "AI Hulud", 2026-12-10. https://www.air.security/blog-posts/ai-hulud
- Bloom Security, "Skill rotsquatting", 2026-12-15. https://bloom.security/blog/skill-rotsquatting
