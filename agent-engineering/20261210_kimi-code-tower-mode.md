---
type: Engineering Note
title: "Kimi Code: Towerモードと並列ツール順序制御"
description: "Kimi Code 2.10.0はオーケストレーションを単一のJavaScriptサンドボックスへ統合し、並列ツール呼び出しの順序制御を追加した。"
tags: [moonshot, kimi-code, sandbox, agent-engineering]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: kimi-code-2-10
    resource: https://go2-ai.com/en/entities/kimi-code/
    title: "Kimi Code entity summary (secondary)"
    author: Secondary aggregation
    last_modified: 2026-12-10
x-pola-company: moonshot
x-pola-category: agent-engineering
x-pola-published: 2026-12-10
x-pola-verification: secondary-only
---

# Overview
Moonshot AIは2026年12月10日にKimi Code CLI 2.10.0とDesktop 1.7.0を公開した。

# Key findings
- Towerモードが個別ツールから単一のTowerExec JavaScriptサンドボックス（`tower.*`）へ統合された（実験的）。
- 並列ツール呼び出しで、依存するシェルコマンドより先にファイル書き込みを完了させる順序制御が追加された。読み取り専用コマンドは並行実行可である。
- 12月3日のDesktop 1.6.0では組織ポリシー強制、ワークスペース切替、ディープリンクが追加された。

# Verification status
GitHubリリースの二次集約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- オーケストレーション自体をサンドボックス内のJSとして実行する設計は、権限境界の置き方として新しい。
- 並列ツール実行では、依存関係に基づく順序制御が正しさの前提になる。

# Relations
- [エージェント工学まとめ](summary.md)
- [Kimi Code CVE](../agent-security/20261130_kimi-code-cve.md)

# Citations
- Moonshot AI, Kimi Code CLI 2.10.0 / Desktop 1.7.0, 2026-12-10 (secondary aggregation checked 2026-12-12).
