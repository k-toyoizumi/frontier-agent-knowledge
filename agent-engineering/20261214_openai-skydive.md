---
type: Agent Engineering
title: "OpenAI Skydive: リアルタイム画面操作と同期安全監視"
description: "Mac画面のライブ映像で操作するSkydive（2026-12-14）。内部活性プローブ＋推論レビューの2段同期監視を採用。公式発表で確認済み。"
tags: [openai, computer-use, activation-probes, monitoring]
status: stable
stale_after: 2027-01-16T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-16T08:35:00+09:00 }
verified: []
sources:
  - id: primary
    resource: https://openai.com/index/meet-skydive/
    title: "Meet Skydive"
    author: OpenAI
    last_modified: 2026-12-14
  - id: reuters
    resource: https://www.reuters.com/technology/what-is-openais-skydive-how-does-it-let-chatgpt-run-your-computer-2026-12-15/
    title: "What is OpenAI's Skydive, and how does it let ChatGPT run your computer?"
    author: Reuters
    last_modified: 2026-12-15
x-pola-company: openai
x-pola-category: agent-engineering
x-pola-published: 2026-12-14
---

# Overview
OpenAIが2026年12月14日に発表したSkydive。ChatGPTのmacOSアプリ内で画面のライブ映像と音声を常時受け取り、クリック・入力・アプリ移動をリアルタイムに行う（GPT-6.1 Terra搭載と報道）。従来のスクリーンショット逐次方式より応答が既定速度で17倍、最速で26倍速いとOpenAIは主張する（同一モデルGPT-6.1 TerraのFast階層との比較）。OSWorld 2.1では精度同等で1タスク約2分対11分（5倍超）とされる。Pro（EEA・英国・スイス除く）とBusiness Premium向けで、利用枠はChatGPT/Codexと共有し週あたり上限がある（Pro 100で5時間、Pro 500既定で25時間等）。

# Key findings
- 速度のため従来のプロンプト単位の安全確認が使えず、同期2段監視を新設したとされる。第1段はモデルの内部活性を読む小さな分類器（activation probe: 内部状態から不正の兆候を高速に拾う仕組み）、第2段が疑わしいものを推論レビューする。
- 公式発表は「実行前にリアルタイムで検査し、危険なら応答や行動を止める」同期型の安全装置の存在のみを述べ、内部構造はGPT-6.1 Terraシステムカード付録に委ねる。活性プローブ2段構成と第1段再現率82.1%は二次分析の主張であり、原典では未確認のため二次情報として分けて扱う。
- 送信や完全削除の前には一時停止して利用者確認を求める。画面映像・音声は保存しないとOpenAIは述べるが、文字起こしや行動記録は安全確認時に保持されうる。
- 全画面が常時送信されるため、機密情報の映り込みと間接プロンプト注入（画面内の悪意ある指示）が主要リスクとして指摘されている。

# Verification status
2026-12-18に公式発表（openai.com/index/meet-skydive）を確認しdraftを解除した。速度・提供条件・プライバシー方針は原典で確認済み。活性プローブの構成と再現率は二次情報のまま明記する。システムカード付録の直接確認は残る。

# Implications for agent development
- 高速エージェントでは事後監査ではなく実行前・同期の監視が要る。プローブの再現率が上限を決めるため、取りこぼし時の封じ込め（権限分離、確認ゲート）とセットで設計する。
- 画面全体を入力にする設計は、見せない範囲の制御（ウィンドウ除外）がなければ機密境界を守れない。

# Relations
- [エージェント工学まとめ](summary.md)
- [METR監視可能性](../external-evaluation/20261215_metr-monitorability-conceal-detect.md)

# Citations
- Meet Skydive, OpenAI, 2026-12-14, checked 2026-12-18. https://openai.com/index/meet-skydive/
- Reuters, "What is OpenAI's Skydive...", 2026-12-15 (secondary).
