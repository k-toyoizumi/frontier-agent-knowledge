---
type: Technical Report Note
title: "ServiceNow AI Platform: サンドボックス脱出CVE-2026-138442がKEV入り"
description: "未認証でスクリプトサンドボックスを脱出し任意コード実行。修正前から限定的悪用、CISA KEV追加2026-12-22、連邦期限12-25。二次整理のため"
tags: [servicenow, cve, sandbox-escape, kev]
status: stable
stale_after: 2027-03-24T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-24T08:35:00+09:00 }
verified: []
sources:
  - id: secondary
    resource: https://tsnmedia.org/servicenow-ai-platform-kev/
    title: "CISA Adds Exploited ServiceNow AI Platform Flaw to KEV (secondary)"
    last_modified: 2026-12-22
x-pola-company: external
x-pola-category: agent-security
x-pola-published: 2026-12-22
---

# Overview
ServiceNow AI PlatformのCVE-2026-138442（unsafe reflection、CWE-470）の記録。CVEレコードとCISA KEVを引用する複数の二次整理で一致するが、原典直接確認未了のためdraft。対象7社外の製品だが、エージェント基盤のサンドボックス封じ込め事例として収録する。

# Key findings
- 未認証リモート攻撃者がスクリプトサンドボックス制限を回避し任意コード実行可能。ServiceNow評価CVSS 4.0で9.3、NVDはCVSS 3.1で10.0。修正（2026-12-17公表、KB3241765）前から限定的悪用を検知。
- CISAは2026-12-22にKEVへ追加し、連邦機関期限は2026-12-25、フォレンジック・トリアージ必須。ホスト型はServiceNowが更新済みで、自己ホスト／パートナー管理が露出する。回避策なし。
- 2026年7月の別サンドボックス脱出CVE-2026-6875とは別件で、7月の修正では防げない。

# Verification status
2026-12-26確認: CISA KEV（2026.12.22版、期限12-25、フォレンジック・トリアージ必須）とServiceNow CVEレコードを引用する複数二次整理で一致し、二次合意として固定してdraft解除。

# Implications for agent development
- 生成スクリプトを実行する基盤では、サンドボックス脱出が即基盤全体の侵害になる。パッチだけでなく侵害痕跡確認（トリアージ）をセットにする。
- 「AI Platform」の名でも実体は従来型の入力検証欠陥。エージェント基盤にも通常の脆弱性管理とKEV監視を適用する。

# Relations
- [エージェントセキュリティまとめ](summary.md)

# Citations
- CISA KEV entry CVE-2026-138442, added 2026-12-22（二次整理経由）。
