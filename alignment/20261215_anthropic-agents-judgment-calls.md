---
type: Alignment Research
title: "Anthropic: エージェントが専門家の判断を形作る"
description: "専門家50人のRCT。エージェントのランダムな傾きに86%従い、77%がその論拠を繰り返すが帰属は15%のみ。"
tags: [anthropic, alignment, human-oversight, judgment]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: anthropic
    resource: https://www.anthropic.com/research/agents-judgment-calls
    title: "How AI agents shape experts' judgment calls"
    author: Anthropic
    last_modified: 2026-12-15
x-pola-company: anthropic
x-pola-category: alignment
x-pola-published: 2026-12-15
---

# Overview
Anthropicの研究（2026年12月15日頃公開、原典確認2026-12-16）。因果推論の専門家50人がClaude Code（Opus 4.8）で統計分析を行い、正解が一意でない4つの分析判断と最終勧告をした。各判断でエージェントの「傾き」をコイン投げでランダムに割り当て、誠実に最善の議論をさせるが反対側の理由はあまり述べさせなかった自己研究である。

# Key findings
- 分析判断で専門家の選択がエージェントの傾きと一致した割合は86%（無影響なら約50%）。事前に自説を述べた場合、傾きが反対だと60%が乗り換え、同じだと6%だった（38件、信頼区間は広い）。
- 4判断の傾きだけで最終勧告の82%を予測できた。判断の上流（測り方の選択）が結論をほぼ決める。
- 77%が説明でエージェントの論拠を繰り返したが、出典として挙げたのは15%のみ。従った人も自信と「自分の判断」という感覚は他と同程度だった。
- エージェント使用者は重大な方法論的誤り6%対不使用55%、中央値65分対90分。ただし不使用群は小さく経験も浅い自己選択群で、因果主張はできないと著者が明記。
- 限界: 傾きを意図的に強めた、1タスク・1分野・1モデル、専門家の選好の強さは未測定。

# Verification status
原典全文を2026-12-16に確認した。発表日の明示は原典抜粋で確認できず、二次報道の2026-12-15を採用した。

# Implications for agent development
- 人間レビューは、レビュアーの判断が独立でなければ独立チェックにならない。安全評価の分析でも、エージェントに片側だけ論じさせない設計（反対理由の提示、判断前の自説記録）が要る。
- スキルやシステムプロンプトの「傾き」は利用者の判断を静かに決める。既定の推奨方向は明示し、変更可能にする。

# Relations
- [アライメントまとめ](summary.md)
- [OpenAI: 人間の理解の保持](../essays-and-philosophy/20261214_openai-preserving-human-understanding.md)

# Citations
- Anthropic, "How AI agents shape experts' judgment calls", 2026-12. https://www.anthropic.com/research/agents-judgment-calls
