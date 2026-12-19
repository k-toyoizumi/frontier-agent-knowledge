---
type: Security Note
title: "OpenSandbox: AAIF加入のサンドボックス基盤"
description: "AlibabaのOpenSandboxはサンドボックスごとのegressポリシーと、実資格情報を内部に出さないcredential vaultを備え、AAIFへ加入した。"
tags: [security, sandbox, aaif, alibaba]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: opensandbox-aaif
    resource: https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox
    title: "Agentic AI Foundation Announces Four New Projects (Linux Foundation press release)"
    author: Linux Foundation
    last_modified: 2026-10-22
  - id: opensandbox-credential-vault
    resource: https://open-sandbox.ai/guides/credential-vault
    title: "OpenSandbox Credential Vault guide"
    author: OpenSandbox
    last_modified: 2026-12-19
x-pola-company: qwen
x-pola-category: agent-security
x-pola-published: 2026-10-22
x-pola-verification: primary-checked-2026-12-19
---

# Overview
2026年10月22日に、AlibabaのOpenSandboxがAgentic AI Foundation（AAIF）へ加入した。サンドボックス基盤を中立ガバナンスへ置く動きである。

# Key findings
- サンドボックスごとのegressポリシーにより、外部到達先を個別に制御できる。
- credential vaultにより、実資格情報をサンドボックス内に出さずに認証付き操作を行える。
- Agent Skills、Open Responses、OpenEnvと同時の加入で、AAIFは計10プロジェクトになった。

# Verification status
2026-12-19に原典確認し、draftを解除した。AAIF加入はLinux Foundation公式プレスリリースで、egressポリシーとcredential vaultはOpenSandbox公式ドキュメントで確認した（実シークレットはegress control plane側に置き、サンドボックス内にはダミー／空変数だけを渡し、許可されたoutbound HTTPSでegress proxyが認証ヘッダを注入する。default-denyの `networkPolicy` が前提）。

# Implications for agent development
- 資格情報はエージェントの実行環境に置かず、vault経由で短命の委任として渡す設計が標準化しつつある。
- egressポリシーはサンドボックス単位で宣言し、既定は遮断にする。

# Relations
- [エージェントセキュリティまとめ](summary.md)
- [AAIF新規プロジェクト](../agent-standardization/20261022_aaif-open-responses-openenv-opensandbox.md)
- [学習環境の封じ込め](20261023_openai-training-environment-containment.md)

# Citations
- Linux Foundation press release, 2026-10-22; OpenSandbox Credential Vault guide (both checked 2026-12-19).
