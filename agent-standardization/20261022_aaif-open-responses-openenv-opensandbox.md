---
type: Standard Note
title: "AAIF新規プロジェクト: Open Responses / OpenEnv / OpenSandbox"
description: "AAIFへOpenAIのOpen Responses、Hugging FaceのOpenEnv、AlibabaのOpenSandboxが加入し、中立ガバナンスの対象がAPIスキーマ、RL環境、サンドボックスへ広がった。"
tags: [aaif, standard, open-responses, openenv]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: aaif-new-projects
    resource: https://www.spandock.com/blog/agentic-ai-foundation-agent-skills-open-responses-opensandbox
    title: "AAIF new projects (secondary)"
    author: Secondary summary
    last_modified: 2026-10-22
x-pola-category: agent-standardization
x-pola-published: 2026-10-22
x-pola-verification: secondary-only
---

# Overview
2026年10月22日に、Agent Skills（Anthropic）に加え、Open Responses（OpenAI、Responses API基盤のプロバイダ横断スキーマ）、OpenEnv（Hugging Face、MCPとGym両対応のRL環境）、OpenSandbox（Alibaba、サンドボックス基盤）がAgentic AI Foundationへ加入し、計10プロジェクトになった。

# Key findings
- OpenSandboxはサンドボックスごとのegressポリシーと、実資格情報をサンドボックス内に出さないcredential vaultを備える。
- Agent SkillsのGOVERNANCE.mdが11月4日に採択され、個人単位の会員制とライセンス（仕様Apache 2.0、文書CC BY 4.0）が定まった。

# Verification status
AAIF発表の二次要約経由で確認した。原典の再確認が望ましいため `draft` とする。

# Implications for agent development
- 中立ガバナンスは「誰が仕様を変えられるか」を変えるが、成熟度と採用は別問題である。
- Alibaba発のOpenSandboxは、中国勢も標準化の担い手に入った事例である。

# Relations
- [エージェント標準化まとめ](summary.md)
- [OpenSandbox](../agent-security/20261022_opensandbox-aaif.md)
- [Agent Skills](20261022_agent-skills-aaif.md)

# Citations
- AAIF announcement at AGNTCon, 2026-10-22 (secondary summary checked 2026-12-12).
