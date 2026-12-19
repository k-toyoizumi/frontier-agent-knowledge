---
type: Governance Note
title: "DeepSeek安全方針の公開と翌日の撤回"
description: "DeepSeekは能力段階と安全マージンに基づく公開可否の方針を公開したが翌日に削除され、将来の最上位モデルがダウンロード可能とは限らなくなった。"
tags: [governance, deepseek, open-weights]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: deepseek-safety-policy
    resource: https://www.trustthebench.com/news/deepseek-open-weight-release-safety-policy
    title: "DeepSeek safety policy publication and withdrawal (secondary)"
    author: Secondary reporting
    last_modified: 2026-12-04
x-pola-company: deepseek
x-pola-category: safety-evaluation
x-pola-published: 2026-12-03
x-pola-verification: secondary-only
---

# Overview
DeepSeekは2026年12月3日に「AI Systemic Risk Management Policy Summary」をTransparency Centerへ公開し、翌12月4日に削除した。理由の公式説明はない。原典PDFは現在取得できず、内容は複数の二次報道の一致点による。

# Key findings
- サイバー攻撃、化学・生物、有害な操作、制御喪失の4領域ごとにL1〜L3の3段階を設定し、L3（世界フロンティア以上）は内部文書化された安全マージンを示せない限りオープンウェイト公開不可とした。
- L2以上では7名以上の倫理委員会が公開を差し止め可能とし、今後の一般モデル公開ではモデルカードに「何を試験し、誰が測り、なぜ公開したか」を記すと約束した。
- 方針自体の撤回か、要約の取り下げかは不明である。12月6日時点でTransparency CenterにはV4とV3.2のモデルカードのみが残る。

# Verification status
2026-12-17に再検索したが原典は確認不能のままである。確認した範囲: DeepSeek公式サイト・Transparency Centerの再公開、原典PDF、公式説明。二次報道の一致点では、12月4日にバナーが消え、原典PDFはHTTP 403（AccessDenied）を返し、公式説明はない。Wayback Machineには12月3〜4日のアーカイブが残ると報じられるが、公式原典ではないため、本書は二次情報の合意として固定し、公式の再公開や説明が出るまで `draft` を維持する。

# Implications for agent development
- 将来のDeepSeek最上位モデルがダウンロード可能とは限らなくなった。依存する配備は代替経路を持つべきである。
- 公開可否の判断材料（評価条件、安全マージン）の開示が論点になる。

# Relations
- [安全性評価まとめ](summary.md)
- [DeepSeek V4 Proの第三者評価](20261125_deepseek-v4-pro-concordia-audit.md)

# Citations
- DeepSeek, "AI Systemic Risk Management Policy Summary", published 2026-12-03, removed 2026-12-04 (secondary reporting checked 2026-12-12).
