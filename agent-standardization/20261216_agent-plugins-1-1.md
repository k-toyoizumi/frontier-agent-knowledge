---
type: Standard Release
title: "Agent Plugins 1.1: ポータブルhooksの標準化と5クライアントの対応"
description: "スキルとMCP設定に加え、5イベントのhooks.jsonと6種のポータブルツールプロファイルを標準化。ChatGPT/Codex、Copilot、Antigravity、Grok Build、Kiroが対応。Google DeepMindがTSCに参加。"
tags: [agent-plugins, standard, hooks, skills, mcp]
status: stable
stale_after: 2027-03-18T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-18T08:35:00+09:00 }
verified: []
sources:
  - id: primary-spec
    resource: https://agent-plugins.org/specification
    title: "Agent Plugins Specification v1.1.0"
    author: Agent Plugins project
    last_modified: 2026-12-16
  - id: launch
    resource: https://vercel.com/changelog/agent-plugins-1-1-brings-portable-hooks-to-agents
    title: "Agent Plugins 1.1 brings portable hooks to agents"
    author: Vercel
    last_modified: 2026-12-16
  - id: openai-plugins
    resource: https://learn.chatgpt.com/docs/plugins
    title: "Plugins"
    author: OpenAI
x-pola-company: standard
x-pola-category: agent-standardization
x-pola-published: 2026-12-16
---

# Overview
Agent Plugins 1.1が2026年12月16日に公開された。スキル（SKILL.md）とMCPサーバー設定を1フォルダで配る包装標準に、第三のコンポーネントとしてポータブルhooksが加わった。仕様書（agent-plugins.org）はv1.1.0をPublishedとしており、ルートの `plugin.json`、`skills/`、`mcp.json`、`hooks.json` という配置と、パッケージ外へのパス解決を拒否する封じ込め規則を規範として定める。対応クライアントはVercelの公開告知、ChatGPTとCodexの実行環境ごとの制約はOpenAIの製品文書を参照する。

# Key findings
- hooksの契約: 5イベント（SessionStart、UserPromptSubmit、PreToolUse、PostToolUse、Stop）。ハンドラはシェル文字列ではなく単一実行ファイル＋argsで、標準入力のJSONを受け、終了コード0で無出力（意見なし）か単一JSONを返す。PreToolUseはツール呼び出しを許可・拒否できる。
- ポータブルツールプロファイル6種（mcp、shell、file.read、file.modify、web.fetch、web.search）: クライアント固有のツール名・入力に加えて共通の見え方を渡し、ハンドラがクライアントごとの解析なしに編集ファイルやコマンドを判定できる。ただしシェル経由の書き込みはfile.modifyに現れないなど、プロファイルは全効果を映さない。hooksはガードレールであってサンドボックスではない。
- 実装状況（二次報道）: 対応クライアントは14に増え、hooks対応はChatGPT/Codex、GitHub Copilot、Google Antigravity、Grok Build、Kiroの5系統。Google DeepMindが技術運営委員会（TSC）に参加し、Amazon、Microsoft、OpenAI、SpaceXSI、Vercelと並ぶ。AnthropicとMetaは対応・TSCのいずれにも名前がないと報じられる。失敗時のfail-open/fail-closedはクライアント定義で、仕様は固定しない。
- OpenAI製品文書（2026-12-26確認）では、プラグインhooksはCodexランタイムで動作し、クラウドで実行されるChatGPTタスクでは未対応。同期されたWorkでは、管理者がAgent Securityで設定したMCP hooksのみ対応する。
- その他: 表示名とアイコン、共有拡張、発行者のプライバシー・利用規約URLが追加された。

# Implications for agent development
- 「硬い規則は決定論的チェックへ」という運用が、クライアント横断で持ち運べる形になった。lint、ポリシー判定、完了チェックをhooksとして1回書いて複数クライアントで使う設計が可能になる。
- hooksはプラグイン提供コードをユーザーの権限で実行する。導入時の信頼境界、署名・ハッシュ、許可リストは依然クライアント任せであり、スキルやMCPサーバーと同じ供給網点検が要る。
- 仕様の存在と実装の範囲を分けて確認する。イベント・プロファイルごとの対応表が公開されていないクライアントでは、未確認として扱う。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Agent Plugins v1.1作業ドラフト（旧）](20261106_agent-plugins-v1-1-draft.md)
- [Interoperable Context](20261207_interoperable-context.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- Agent Plugins Specification v1.1.0, checked 2026-12-18. https://agent-plugins.org/specification
- Vercel, Agent Plugins 1.1 announcement, 2026-12-16. https://vercel.com/changelog/agent-plugins-1-1-brings-portable-hooks-to-agents
- OpenAI, Plugins, checked 2026-12-26. https://learn.chatgpt.com/docs/plugins
