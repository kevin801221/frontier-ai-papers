# Mamba-3: Improved Sequence Modeling using State Space Principles

> 領域：LLM（大語言模型） ｜ arXiv [2603.15569](https://arxiv.org/abs/2603.15569) ｜ 發表 2026-03-16 ｜ [PDF](https://arxiv.org/pdf/2603.15569)

| 項目 | 內容 |
|------|------|
| 標題 | Mamba-3: Improved Sequence Modeling using State Space Principles |
| 作者 | Aakash Lahoti, Kevin Y. Li, Berlin Chen, et al. |
| 發表 | 2026-03-16（arXiv 2603.15569） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2026-03｜Mamba-3，新一代狀態空間模型(SSM)序列建模 |
| 連結 | [Abstract](https://arxiv.org/abs/2603.15569) ・ [PDF](https://arxiv.org/pdf/2603.15569) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：推理時運算（inference-time compute）已成為 LLM 效能的重要驅動力，使推理效率與模型品質並列為設計核心。Transformer 雖品質強，但二次方運算與線性記憶體讓推理昂貴；而近年許多線性模型為了演算法效率犧牲了品質與能力（例如 state tracking 任務失敗），且理論上的線性推理在實際硬體上仍不夠高效。

**方法**：以「推理優先（inference-first）」視角、從狀態空間模型（SSM）觀點出發，結合三項核心改進：(1) 由 SSM 離散化推導出更具表達力的遞迴；(2) 複數值的狀態更新規則，帶來更豐富的 state tracking；(3) 多輸入多輸出（MIMO）形式，在不增加解碼延遲下提升表現。再加上架構精修，構成 Mamba-3。

**關鍵貢獻**：
- 提出更具表達力的 SSM 離散化遞迴。
- 複數值狀態更新規則，強化狀態追蹤能力。
- MIMO 形式：不增加 decode 延遲即提升效能。
- 1.5B 規模下較次佳模型（Gated DeltaNet）平均下游準確率提升 0.6 個百分點，MIMO 變體再增 1.2 點（合計 1.8 點）；半個 state size 即達到與 Mamba-2 相當的困惑度，推進效能-效率的 Pareto 前沿。

**為什麼重要**：在推理成本日益關鍵的當下，Mamba-3 證明子二次方模型能同時兼顧品質與效率，為長上下文與高吞吐推理提供 Transformer 之外的可行替代路線。

## 🇬🇧 English Summary

**Problem**: As inference-time compute drives LLM performance, inference efficiency matters as much as quality. Transformers are expensive due to quadratic compute and linear memory, while many recent linear models sacrifice quality and capability (e.g., state tracking) for efficiency, and their linear inference remains hardware-inefficient in practice.

**Approach**: Taking an inference-first, state space model (SSM) perspective, Mamba-3 combines three improvements: (1) a more expressive recurrence from SSM discretization, (2) a complex-valued state update rule for richer state tracking, and (3) a multi-input, multi-output (MIMO) formulation that boosts performance without increasing decode latency, plus architectural refinements.

**Key contributions**:
- More expressive SSM-discretization recurrence.
- Complex-valued state updates for stronger state tracking.
- MIMO formulation with no added decode latency.
- At 1.5B, +0.6 pts average downstream accuracy over Gated DeltaNet (+1.2 more with MIMO, 1.8 total); matches Mamba-2 perplexity at half the state size, advancing the performance-efficiency Pareto frontier.

**Why it matters**: It shows sub-quadratic models can match quality while staying efficient, offering a viable non-Transformer path for long-context, high-throughput inference.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability。
- **同領域**：06 GLM-5（同為 LLM 模型與效率方向）；Nemotron 3 Super（同樣採用 hybrid Mamba 架構）。
