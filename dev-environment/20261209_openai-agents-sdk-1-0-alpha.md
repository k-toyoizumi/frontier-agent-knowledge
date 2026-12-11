---
type: Playbook
title: "OpenAI Agents Python SDK alpha.6とClassicの実行上限"
description: "OpenAI Agents Python SDK v1.0.0-alpha.6ではv1のmax_turns既定がNoneになった。"
tags: [openai, sdk, dev-environment, codex]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: process:chatgpt-codex, at: "2026-12-12T01:15:48+09:00" }
verified: []
sources:
  - resource: "https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6"
x-pola-company: openai
x-pola-category: dev-environment
x-pola-published: 2026-12-09
x-pola-verification: primary-scoped
---

# 要点

OpenAI Agents Python SDK v1.0.0-alpha.6ではv1のmax_turns既定がNoneになった。

12月9日の変更記録 #6541。alpha.5は10呼び出し、Classicは引き続き10。実行経路を固定し、runとstreamの双方で明示上限と停止をテストする。

## 根拠と関連文書

[資料1](https://github.com/openai/openai-agents-python/releases/tag/v1.0.0-alpha.6) ・ [改訂前の記録](https://github.com/k-toyoizumi/frontier-agent-knowledge/blob/0cf27ec3a6b405664c00056794fee4ecf63152b4/dev-environment/20261209_openai-agents-sdk-1-0-alpha.md)

- [開発環境への適用まとめ](summary.md)
- [開発環境ベースライン](20261212_dev-environment-baseline-v1.md)
- [A2Aの現状](../agent-standardization/20261208_a2a-status.md)
