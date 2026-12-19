---
type: Standard Note
title: "AAIF新規プロジェクト: Open Responses / OpenEnv / OpenSandbox"
description: "AAIFへOpenAIのOpen Responses、Hugging FaceのOpenEnv、AlibabaのOpenSandboxが加入し、中立ガバナンスの対象がAPIスキーマ、RL環境、サンドボックスへ広がった。"
tags: [aaif, standard, open-responses, openenv]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: aaif-new-projects
    resource: https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox
    title: "Agentic AI Foundation Announces Four New Projects (Linux Foundation press release)"
    author: Linux Foundation
    last_modified: 2026-10-22
  - id: opensandbox-credential-vault
    resource: https://open-sandbox.ai/guides/credential-vault
    title: "OpenSandbox Credential Vault guide"
    author: OpenSandbox
    last_modified: 2026-12-19
x-pola-category: agent-standardization
x-pola-published: 2026-10-22
x-pola-verification: primary-checked-2026-12-19
---

# Overview
2026年10月22日に、Agent Skills（Anthropic）に加え、Open Responses（OpenAI、Responses API基盤のプロバイダ横断スキーマ）、OpenEnv（Hugging Face、MCPとGym両対応のRL環境）、OpenSandbox（Alibaba、サンドボックス基盤）がAgentic AI Foundationへ加入し、計10プロジェクトになった。

# Key findings
- OpenSandboxはサンドボックスごとのegressポリシーと、実資格情報をサンドボックス内に出さないcredential vaultを備える（出典はAAIF発表ではなくOpenSandbox公式ドキュメント。egress control plane側に実シークレットを置き、サンドボックス内にはダミー／空変数だけを渡し、許可されたoutbound HTTPSでegress proxyが認証ヘッダを注入する。default-denyの `networkPolicy` が前提）。
- Agent SkillsのGOVERNANCE.mdが11月4日に採択され、個人単位の会員制とライセンス（仕様Apache 2.0、文書CC BY 4.0）が定まった。

# Verification status
2026-12-19にLinux Foundation公式プレスリリースで原典確認し、draftを解除した。4件追加で計10プロジェクト（既存6件: A2A、Agent Router、agentgateway、AGENTS.md、goose、MCP）という主張は原典どおり。egressポリシーとcredential vaultはプレスリリースに記載がなく、OpenSandbox公式ドキュメントで別途確認した。

# Implications for agent development
- 中立ガバナンスは「誰が仕様を変えられるか」を変えるが、成熟度と採用は別問題である。
- Alibaba発のOpenSandboxは、中国勢も標準化の担い手に入った事例である。

# Relations
- [エージェント標準化まとめ](summary.md)
- [OpenSandbox](../agent-security/20261022_opensandbox-aaif.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- Linux Foundation press release, 2026-10-22 (checked 2026-12-19). https://www.linuxfoundation.org/press/agentic-ai-foundation-announces-four-new-projects-agent-skills-open-responses-openenv-and-opensandbox
