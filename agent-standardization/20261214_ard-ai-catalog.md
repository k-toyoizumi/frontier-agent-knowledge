---
type: Standard Note
title: "ARDとAI Catalog：エージェント発見の信頼層"
description: "Googleが2026-12-14に、MCPサーバー・スキル・A2Aエージェントを発見するための2仕様と署名付き信頼マニフェスト、SAP等の実装状況を公表した。"
tags: [ard, ai-catalog, discovery, mcp, a2a, skills, trust]
status: stable
stale_after: 2027-01-15T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-15T08:35:00+09:00 }
verified: []
sources:
  - id: google
    resource: https://developers.googleblog.com/connecting-the-agentic-web-with-ard-and-ai-catalog/
    title: "Discovery with trust: ARD and AI Catalog"
    author: Google
    last_modified: 2026-12-14
x-pola-company: google
x-pola-category: agent-standardization
x-pola-published: 2026-12-14
---

# Overview
Googleは2026年12月14日、エージェント発見（どのツール／スキル／エージェントが存在するかを実行時に見つける仕組み）のオープンな2仕様、AI CatalogとAgentic Resource Discovery（ARD）を説明した。これはMCPやA2Aそのものの改訂ではなく、その上に載る「発見と信頼」の層である。仕様の存在と実装は区別が必要で、GoogleはSAP Agent GatewayのGA（一般提供）など複数社の実装を挙げたが、対象7社全体の対応表は未確認である。

# Key findings
- AI Catalogは `/.well-known/ai-catalog.json` に機械可読な目録を置く仕様、ARDはその上に `/.well-known/ard.json` の検索用マニフェスト、実行時クエリ、連携検索（federated referrals）を足す。
- 索引対象は4種: Agent Plugins、Agent Skills、MCPクライアント／サーバー、A2Aエージェント。スキルは `representativeQueries` で順位付けし、必要なものだけ読み込む（progressive disclosure）。
- 信頼の4統制: (1) 発行者の名前空間所有（DNS、SPIFFE/SPIRE、DID、Agent Name Service）、(2) 暗号的来歴（`trustManifest`、RFC 8785 JSON正規化＋分離JWS署名、またはOCI署名）、(3) メタデータ閲覧と実行認可の分離（実行時はOAuth／mTLS／決済トークン）、(4) 企業ゲートウェイでのポリシー強制（DLP、レート制限、許可リスト、監査ログ）。
- 実装としてGoogleが挙げたもの: SAP Agent Gateway（GA）、AWS Agent Registryとの連携、GitHub Agent Finder、Hugging FaceのHub／CLI統合、Chrome Lighthouseの `ard.json` 適合監査、Google AntigravityのAgent Plugins対応。いずれもGoogleの主張であり、各社の原典での個別確認は未実施。
- MIT Media Lab（Project NANDA）、Cisco Outshift（AGNTCY）、Googleの共同論文「A Global Switchboard for the Agentic Web」が、企業・中小・個人の発見の島をつなぐ設計を示した。DNS-SVCB経由の発見を扱うARD Internet-Draftも存在する（IETF標準化は未確定）。

# Verification status
Google Developers Blog原典を2026-12-15に確認した。採用各社の実装範囲と、Anthropic／OpenAI／Meta／中国3社の対応は未確認。

# Implications for agent development
- 発見は許可ではない。目録で見つけたスキル／MCPサーバー／A2Aエージェントは、署名検証と実行時認可を通してから呼ぶ。未検証のコミュニティ目録から直接ツールを引く構成は避ける。
- 自分のスキル／サーバーを公開する場合は、well-known目録＋署名付きマニフェストを用意すると、発見と来歴検証の両方に対応できる。

# Relations
- [エージェント標準化まとめ](summary.md)
- [Skills over MCP](20261124_skills-over-mcp.md)
- [A2Aの現状](20261208_a2a-status.md)
- [Interoperable Context](20261207_interoperable-context.md)

# Citations
- Google, "Discovery with trust: How we are connecting the agentic web with ARD and AI Catalog", 2026-12-14. https://developers.googleblog.com/connecting-the-agentic-web-with-ard-and-ai-catalog/
