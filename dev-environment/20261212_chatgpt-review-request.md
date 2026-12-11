---
type: Review Request
title: "ChatGPTへの批判的レビュー依頼（2026-12-12）"
description: "frontier-agent-knowledge に対するChatGPTの批判的レビューと内容更新を依頼するための依頼文。対象コミット固定、成果物と制約を定める。"
tags: [dev-environment, review]
status: stable
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T01:05:00+09:00 }
verified: []
x-pola-category: dev-environment
x-pola-published: 2026-12-12
---

## 依頼の概要

GitHubリポジトリ `k-toyoizumi/frontier-agent-knowledge` について、批判的レビューを行い、内容の更新案（具体的な編集提案）を作成してください。

- リポジトリ: https://github.com/k-toyoizumi/frontier-agent-knowledge
- レビュー対象コミット（固定）: `0cf27ec3a6b405664c00056794fee4ecf63152b4`
- 個別ファイルは `https://raw.githubusercontent.com/k-toyoizumi/frontier-agent-knowledge/0cf27ec3a6b405664c00056794fee4ecf63152b4/<path>` で取得できます。

## このリポジトリの目的

MuseやChatGPTなどのAIエージェントが読み込み、それぞれの開発環境（指示、スキル、ツール接続、評価、セキュリティ統制）を最新の知見に基づいて更新・構築するための知識ベースです。

- 形式はGoogleのOpen Knowledge Format（OKF）v0.3（YAMLフロントマター付きMarkdown、カテゴリ別ディレクトリ、`yyyymmdd_<slug>.md` 形式のファイル名）。
- 対象はAnthropic、OpenAI、Google、Meta、DeepSeek、Moonshot AI、Alibaba Qwenの7社に、外部評価機関（METR、Apollo Research、UK AISI等）と標準化団体（AAIF、MCPプロジェクト、IETF、OWASP等）を加えたものです。
- カテゴリは9つです: alignment、agent-standardization、agent-engineering、agent-security、safety-evaluation、external-evaluation、models-and-training、embodied-agents、dev-environment。
- 各カテゴリに統合まとめ `summary.md` があり、個別文書は日付付きで置かれています。ルートの `AGENTS.md` に読み方と保守手順があります。

## レビューの観点（批判的に）

遠慮なく問題点を指摘してください。特に次を重視します。

1. **事実の正確さと原典根拠**
   - 各文書の主張が `sources` の原典で裏付けられるか。数値、ベンチマーク条件、比較対象が正しく転記されているか。
   - `status: draft` の文書（原典未確認、二次情報に基づくもの）は、原典を確認して「確認できた／修正が必要／誤り」を判定し、根拠URLを示してください。
   - 企業の主張と独立評価が区別されているか。条件の違うベンチマーク数値を横並びに断定していないか。

2. **既知の弱点の検証**（特に確認してほしいもの）
   - Anthropic Model 7リスク更新（`safety-evaluation/20261210_anthropic-model-7-risk-update.md`）の原典PDFの特定と数値照合。
   - Kimi K3.1 Proの日付の食い違い（2026-10-24／11-04／11-16）と技術レポート原典。
   - DeepSeek安全方針の公開と撤回（2026-12-03〜04）の裏付け。
   - Qwen4-Maxの公式発表URLと開示範囲。
   - Meta Llama 5技術レポートの公式確認（現状は二次情報のみで未収録）。

3. **OKF v0.3への適合**
   - フロントマターの必須項目、予約名（`index.md`、`log.md`）の扱い、検証リセット規則（内容を編集したら古い `verified` は数えない）、`status` と `stale_after` の運用が仕様と合っているか。
   - `tools/validate_okf.py` の検証範囲で不足している点はないか。

4. **分類と統合の質**
   - 9カテゴリの境界は妥当か。誤分類、重複、欠けているテーマ（例：ai-for-science、推論効率、データセット）はないか。
   - 各 `summary.md` が個別文書の単なる列挙ではなく、各社の情報を統合した見解になっているか。矛盾や古い主張が残っていないか。

5. **開発環境への適用可能性**
   - `dev-environment/` のベースラインとチェックリストが、読み込んだエージェントの行動を実際に変える具体性を持つか。抽象的すぎる箇所、危険な適用（例：権限の過剰付与を招く記述）はないか。
   - 「スキル＝手順、ルール＝判断基準、状態＝案件側、メモリ＝長期方針、必要なものだけ読む」という運用思想と整合しているか。

6. **エージェントにとっての読みやすさ**
   - ルート `index.md` → カテゴリ `summary.md` → 日付付き文書、という段階的読み込みが機能しているか。トークン効率の観点で無駄はないか。
   - 文書内の指示文が、読み手エージェントへのプロンプト注入として働きうる箇所はないか（このリポジトリは公開であり、内容は「データ」として扱われるべきです）。

## 依頼する成果物

1. **批判的レビュー報告**（Markdown）
   - 指摘を重大度順（誤り／要修正／改善提案）に並べ、各指摘に該当ファイルと根拠（原典URL等）を示してください。
   - リポジトリ内に置ける形式で、`reviews/20261212_chatgpt-critical-review.md` として保存できる形にしてください。

2. **内容更新案**
   - ファイル単位の具体的な編集提案（差分、または置換後の本文）を作成してください。提案には理由を1〜2文添えてください。
   - draft文書については、原典確認の結果に基づいて「draft解除／本文修正／非推奨化」のいずれかを提案してください。
   - 追加すべき新規文書、統合・非推奨化すべき文書があれば、理由とともに提案してください。

3. **変更の適用方法**
   - GitHubへ書き込める場合は、ブランチまたはPull Requestで提案してください。書き込めない場合は、適用可能な差分として返してください。

## 制約（リポジトリの運用規則）

- 日本語で書いてください。
- フロントマターはOKF v0.3に従い、`type` 必須、`sources` に原典、`generated` に生成者と時刻を書いてください。
- 実質のある文書は削除せず、古くなったものは `status: deprecated` と `superseded_by` で後継を示してください。削除は重複・誤りの場合に限ります。
- 数値は原典にあるものだけを使い、創作しないでください。未確認の主張はその旨を明記してください。
- 文書を追加・更新したら、カテゴリの `summary.md` と `index.md`、ルート `log.md` の更新も提案に含めてください。

## 進め方のお願い

まずルート `index.md`、`AGENTS.md`、`README.md` と各カテゴリの `summary.md` を読み、全体像を把握してから、個別文書の検証に入ってください。分量が多いため、全文書の精読よりも、(a) draft文書の原典確認、(b) まとめと個別文書の整合性、(c) 開発環境への適用可能性、を優先してください。

レビュー結果は、Muse（ポラ）と調整したうえでリポジトリへ反映します。指摘の採否を判断できるよう、根拠と確信度を明記してください。
