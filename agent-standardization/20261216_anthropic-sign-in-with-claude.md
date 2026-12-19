---
type: Product Update
title: "Anthropic: Sign in with Claude（ベータ）"
description: "Claudeアカウントで対応プラグイン・アプリへ登録/ログイン。22件対応、クレジットやプラン利用量は含まない。同一性層の実装進展。"
tags: [anthropic, identity, oidc, plugins]
status: stable
stale_after: 2027-01-17T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-17T08:35:00+09:00 }
verified: []
sources:
  - id: anthropic
    resource: https://claude.com/resources/articles/connect-plugins-with-claude-account
    title: "Let users sign up and connect to your plugin with their Claude account"
    last_modified: 2026-12-16
x-pola-company: anthropic
x-pola-category: agent-standardization
x-pola-published: 2026-12-16
---

# Overview
Anthropicが2026年12月16日にベータ開始。開発者はプラグインのMCPサーバー又は自社ログインページにClaudeをサインイン選択肢として追加できる。対応22プラグイン（Airtable、Zapier、Vercel、WordPress.com等）、Free/Pro/Max/Ultra/Team対象。アカウント作成とログイン専用で、Claudeクレジットやプラン利用量は含まれない。

# Key findings
- 仕様変更ではなく実装進展。二次報道によればOpenID Connect認可コードフロー＋PKCEで、アプリが受け取るのは識別子と承認された名前・メールのみ。資格情報は渡らない。
- サインインとプラグイン接続は別段階。同一性（誰か）と認可（何をしてよいか）を分ける設計。
- Enterpriseは対象外で、別ログイン経路の用意が開発者に求められると二次報道。

# Implications for agent development
- エージェント同一性・委任の標準化が未完の間、既存OIDCで「人間の同一性」だけ先に解く実装が増える。AAIFの橋渡し論と対で読む。

# Relations
- [エージェント標準化まとめ](summary.md)
- [AAIF: Agent Skillsの橋渡し](20261216_aaif-agent-skills-bridge.md)

# Citations
- Anthropic, "Let users sign up and connect to your plugin with their Claude account", 2026-12-16. https://claude.com/resources/articles/connect-plugins-with-claude-account
