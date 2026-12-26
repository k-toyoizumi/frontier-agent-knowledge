---
type: Technical Report Note
title: "LiteLLM: 任意の仮想キーからマスターキー窃取（GHSA-6g5v-v6mm-qqfv）"
description: "2026-12-18に5件のアドバイザリ。最重度CVSS 9.9はContent-Typeの大文字小文字による解析差で認可チェックを回避し、環境変数（マスターキー含む）を読める。修正版1.114.1等。"
tags: [litellm, gateway, ssrf, credential-theft, mcp]
status: stable
stale_after: 2027-03-21T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-21T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-december-advisories-admin-takeover/
    title: "LiteLLM's December Advisories: Any Virtual Key to Gateway Admin"
    author: Cloud Security Alliance
    last_modified: 2026-12-18
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-18
---

# Overview
BerriAIは2026年12月18日にLiteLLM Proxyのセキュリティアドバイザリ5件を公開したと複数二次情報が一致する。CVE未割当、実悪用の確認報告なし（2026-12-19時点の二次情報）。GHSA原典本文は本収集では直接取得できていない。

# Key findings
- GHSA-6g5v-v6mm-qqfv（CVSS 9.9）: 認証層とルートハンドラがリクエスト本文を2回読み、混在ケースのContent-Typeで解釈が食い違う。単一モデル限定の仮想キーでも、プロバイダAPIキーの送信先変更、内部ホスト到達、環境変数（マスターキー・DB URL・クラウド認証情報）の読み取りが可能とされる。
- 修正版は1.108.33 / 1.112.9 / 1.113.7 / 1.114.1。12月16日に修正版とされた1.114.0は影響範囲内であり再更新が要る。
- `general_settings.parse_request_body_like_route: false`は旧挙動に戻し欠陥を再導入する。
- パッチだけでは既に作られたproxy_adminや窃取済みキーは無効化されない。キー回転と管理者棚卸しが要る。
- 2週間のエンバーゴ中、修正は非公開レジストリのイメージにのみ存在したとされる。開示運用として記録する。

# Verification status
2026-12-22再確認: GHSA-6g5v-v6mm-qqfvの題名・CVSS 9.9・影響/修正版・回避策が、アドバイザリ本文を引用する複数二次情報で一致したためdraft解除。CVEなし・実悪用報告なしの範囲は2026-12-18時点として維持する。

# Implications for agent development
- モデルゲートウェイは全プロバイダキーを集約する単一障害点。認可チェックと実行が同じ解析結果を見ること（解析の一元化）を設計原則にする。
- エージェントに渡す仮想キーは最小範囲でも、ゲートウェイ側欠陥で全権化しうる前提で監視する。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [zotero-mcp-server侵害](20261210_zotero-mcp-supply-chain.md)

# Citations
- Cloud Security Alliance, "LiteLLM's December Advisories: Any Virtual Key to Gateway Admin", 2026-12-18. https://labs.cloudsecurityalliance.org/research/csa-research-note-litellm-december-advisories-admin-takeover/
