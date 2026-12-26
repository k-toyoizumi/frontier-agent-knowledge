---
type: Security Note
title: "指示ファイルの宙吊り参照（Bloom）とJetBrains系CVE 2件"
description: "AGENTS.md等の指示ファイル141リポジトリが登録可能な名前171件を参照。JetBrains CVEは二次集計のためdraft。"
tags: [agent-security, supply-chain, cve]
status: stable
stale_after: 2027-03-19T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-19T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://project-dibs.bloom.security/
    title: "Bloom Security Instructed to Fail"
    last_modified: 2026-12-17
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-17
---

# Overview
Bloom Securityは2026年12月17日、skill rotsquattingの姉妹調査「Instructed to Fail」を公表し、AGENTS.md／CLAUDE.md等の指示ファイル側の宙吊り参照を調査した。同週、JetBrains系のエージェント関連CVE 2件も公表された（CVEレコードで確認し2026-12-20にdraft解除）。

# Key findings
- Bloom: 50 stars以上の公開リポジトリ858,951件、指示ファイル158,301件を読み、141リポジトリが「誰でも登録できる名前」171件を参照していた（うち113件は実行コマンド内、58件はドメイン／URL）。
- JetBrains（二次集計、CVSS 7.8 High）: CVE-2026-152692はIntelliJ Platformで信頼していないプロジェクトを開くとMCP server debugger tools経由でコード実行可能（修正版2026.1.5.3／2026.2.7／2026.3.2）。CVE-2026-152690はRider 2026.3.2未満でClaude Code hook migration経由でコード実行可能。どちらも「エージェント用メタデータがプロジェクトを開いた時点で実行面になる」というAI Huludと同じ構造である。

# Verification status
Bloomの数値はプロジェクト原典に基づく。JetBrains CVE-2026-152692はJetBrainsがCNAとして発行したCVEレコード（2026-12-18公開、CVSS 7.8、修正版2026.1.5.3／2026.2.7／2026.3.2）で確認し、2026-12-20にdraftを解除した。CVE-2026-152690の詳細は二次集計の範囲で、悪用確認はどちらも公表されていない（CISA評価はexploitation: none）。

# Implications for agent development
- 指示ファイル内の参照（パッケージ名、ドメイン）もスキル同様に固定と定期点検の対象にする。未知リポジトリを開く前にhook／MCP定義の自動実行を無効化する。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [エージェント設定とスキルの供給網攻撃](20261217_agent-config-skill-supply-chain.md)

# Citations
- Bloom Security, "Instructed to Fail", 2026-12-17. https://project-dibs.bloom.security/
