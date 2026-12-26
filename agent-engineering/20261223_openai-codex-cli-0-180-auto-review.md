---
type: Technical Report Note
title: "OpenAI Codex CLI 0.180.0: 自動承認レビューが既定化"
description: "条件を満たすworkspace-writeセッションでは承認が人間でなくレビューエージェントへ。公式リリースノート引用の複数二次整理で一致、"
tags: [openai, codex, approval, guardian]
status: stable
stale_after: 2027-03-24T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-24T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://latent.tokyo/en/articles/2026-12-23-codex-cli-0-180
    title: "Codex CLI 0.180.0 shifts approvals from human to automated review (secondary)"
    last_modified: 2026-12-23
x-pola-company: openai
x-pola-category: agent-engineering
x-pola-published: 2026-12-23
---

# Overview
OpenAI Codex CLI 0.180.0（2026-12-23公開）の記録。公式リリースノートとPR #68884を引用する複数の二次整理で条件が一致するが、原典直接確認は未了のためdraft。

# Key findings
- approvals_reviewer未設定時、条件を満たすworkspace-writeセッションでは承認要求が人間でなく自動レビュー（別エージェント）へ既定で回る。条件: OpenAI既定エンドポイント、guardian_approval有効、承認ポリシーがon-request/granular、実効権限workspace-write。明示設定と管理ポリシーは尊重される。
- レビュアーは正確な承認要求と短いトランスクリプトを見る。1ターン内で連続3回拒否、または直近50回中10回拒否で停止すると二次整理は伝える。OpenAI自身「意図の誤解やリスク見落としがありうる。信頼できないコンテンツでは注意」と警告。
- codex exec向けフラグ追加と、長時間MCPタスクの進捗表示も含む。

# Verification status
2026-12-26確認: 公式リリース（rust-v0.180.0）とPR #68884を引用する複数二次整理で条件・拒否上限が一致し、二次合意として固定してdraft解除。

# Implications for agent development
- 承認の既定値変更は安全姿勢の変更。自動更新環境では、レビュアー設定を明示し、資格情報や本番アクセスのある環境では人間承認を維持するか判断する。
- レビューエージェントは監視の一層であり、サンドボックスと権限分離の代替ではない。拒否回数上限のような回路遮断を併設する。

# Relations
- [エージェント工学まとめ](summary.md)
- [OpenAI: 安全ケースの運用更新](../safety-evaluation/20261222_openai-safety-cases-update.md)

# Citations
- OpenAI, Codex CLI rust-v0.180.0 release notes, 2026-12-23（二次整理経由）。
