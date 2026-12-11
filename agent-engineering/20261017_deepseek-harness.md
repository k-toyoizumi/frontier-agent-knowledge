---
type: Engineering Note
title: "DeepSeek Harness: 全てプラグインのエージェント基盤"
description: "DeepSeek公式のエージェントフレームワークはモデルアダプタからループまで全てプラグインとし、モデルとハーネスの垂直統合を進めている。"
tags: [deepseek, harness, agent-engineering]
status: draft
stale_after: 2027-01-12T00:00:00+09:00
generated: { by: muse/pola, at: 2026-12-12T00:50:00+09:00 }
verified: []
sources:
  - id: deepseek-harness
    resource: https://origotech.dev/articles/deepseek-v4-1-flash-technical-deep-dive-kv-cache/
    title: "DeepSeek V4.1 Flash technical deep dive (secondary)"
    author: Secondary summary
    last_modified: 2026-10-17
x-pola-company: deepseek
x-pola-category: agent-engineering
x-pola-published: 2026-10-17
x-pola-verification: secondary-only
---

# Overview
DeepSeek Harnessは、DeepSeek公式のエージェントフレームワーク（GitHub: deepseek-ai/deepseek-harness、MIT）である。V4.1-Flash-1017ではHarness 0.2.1-rc.1以降が推奨され、Harnessに合わせた調整が明記された。

# Key findings
- モデルアダプタ、ツール、ログ、エージェントループまで全てプラグインという設計で、Webインターフェースを持つ。
- V4.1-Flashの技術核はグローバルKVキャッシュ890バイト/トークンで、V4-Flashの約1/4である。複数エージェント条件ではProgramBench Almost@1が単独20.39%から8時間で30.04%へ上がった。

# Verification status
公開日の正確な特定と一次資料の直接確認が残るため `draft` とする。

# Implications for agent development
- モデルとハーネスを同梱で調整する垂直統合が中国勢でも進んでいる。
- プラグイン化されたループは、統治（予算・台帳・承認）を差し込む場所として参考になる。

# Relations
- [エージェント工学まとめ](summary.md)
- [DeepSeek V4.1-Flash-1017](../models-and-training/20261017_deepseek-v4-1-flash-1017.md)

# Citations
- DeepSeek Harness (GitHub: deepseek-ai/deepseek-harness), 2026-10 (secondary summary checked 2026-12-12).
