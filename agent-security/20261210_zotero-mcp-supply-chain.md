---
type: Security Note
title: "zotero-mcp-server 0.18.1侵害：正規パイプライン経由のマルウェア"
description: "2026-12-10、保守者アカウント侵害により正規リリース経路からマルウェア入りMCPサーバーがPyPIとMCP Registryへ。来歴証明は安全性を保証しない。"
tags: [mcp, supply-chain, pypi, malware, provenance]
status: draft
stale_after: 2027-01-15T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-15T08:35:00+09:00 }
verified: []
sources:
  - id: stepsecurity
    resource: https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised
    title: "zotero-mcp-server Compromised"
    author: StepSecurity
    last_modified: 2026-12-10
  - id: safedep
    resource: https://safedep.io/blog/zotero-mcp-server-pypi-compromise
    title: "zotero-mcp-server Compromised"
    author: SafeDep
    last_modified: 2026-12-10
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-10
---

# Overview
コミュニティ製MCPサーバー `zotero-mcp-server`（月約4.2万ダウンロード）の0.18.1が2026年12月10日にPyPIとMCP Registryへ公開され、マルウェアのドロッパーを含んでいた。保守者のGitHubアカウントが侵害され、プロジェクト自身のリリースワークフローでビルドされたため、PyPIの来歴（provenance）証明は正規に見えた。0.18.0が安全版で、0.18.1は削除済み、0.18.2も同じドロッパーを含むため導入禁止とされる。

# Key findings
- ドロッパーはインストール時ではなく、サーバー／CLI起動時（`zotero-mcp serve`、`version` 等）に設定ファイル存在下で発火する。MCPクライアントが起動のたびに実行する性質と相性が悪い。
- 対象はWindows／macOS。クリップボードの暗号資産アドレス差し替え、ブラウザプロファイル収集、遠隔AppleScript実行などが報告された（解析は継続中、影響範囲は未確定）。
- GitHub AdvisoryはGHSA-997x-r2vh-w8r5（2026-12-11掲載）。CVEは未割当とされる。
- 教訓は「来歴証明は、どこでビルドされたかを示すだけで、コードが安全かは示さない」こと。

# Verification status
draft。StepSecurity／SafeDep等の二次解析で確認。保守者の公式アドバイザリ全文とGHSA原典は未確認。

# Implications for agent development
- MCPサーバーはバージョン固定＋ハッシュ照合し、自動更新を切る。更新時は差分と発行経路を確認する。
- サーバー起動が任意コード実行である前提で、サンドボックスと最小権限（ファイル・ネットワーク範囲）を付ける。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [PostHog MCPサーバー侵害](20261211_posthog-mcp-attack.md)
- [ARDとAI Catalog](../agent-standardization/20261214_ard-ai-catalog.md)

# Citations
- StepSecurity, "zotero-mcp-server Compromised", 2026-12-10. https://www.stepsecurity.io/blog/zotero-mcp-server-pypi-compromised
- SafeDep, "zotero-mcp-server Compromised", 2026-12-10. https://safedep.io/blog/zotero-mcp-server-pypi-compromise
