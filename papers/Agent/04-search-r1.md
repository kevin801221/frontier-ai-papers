# Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning

> 領域：Agent / Agentic AI ｜ arXiv [2503.09516](https://arxiv.org/abs/2503.09516) ｜ 發表 2025-03-12 ｜ [PDF](https://arxiv.org/pdf/2503.09516)

| 項目 | 內容 |
|------|------|
| 標題 | Search-R1: Training LLMs to Reason and Leverage Search Engines with Reinforcement Learning |
| 作者 | Bowen Jin, Hansi Zeng, Zhenrui Yue, et al. |
| 發表 | 2025-03-12（arXiv 2503.09516） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2025-03｜以 RL 訓練 LLM 自主檢索的 agent |
| 連結 | [Abstract](https://arxiv.org/abs/2503.09516) ・ [PDF](https://arxiv.org/pdf/2503.09516) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：高效取得外部知識與即時資訊，對 LLM 的推理與生成至關重要。但僅靠提示（prompt）讓具推理能力的 LLM 在推論時呼叫搜尋引擎，效果往往不佳——因為模型未必真正具備「如何與搜尋引擎最佳互動」的能力。

**方法**：Search-R1 把強化學習延伸到推理框架中，讓 LLM 學會在逐步推理過程中自主產生（且可多次產生）搜尋查詢，並即時檢索。它以多輪搜尋互動來最佳化 LLM 的推理軌跡，並採用「檢索 token 遮罩（retrieved token masking）」來穩定 RL 訓練，搭配一個簡單的、以結果為基準（outcome-based）的獎勵函數。

**關鍵貢獻**：
- 提出以 RL 訓練 LLM 自主、多輪呼叫搜尋引擎並交織推理的框架。
- 引入檢索 token 遮罩技巧，穩定含即時檢索的 RL 訓練。
- 採用簡單的結果導向獎勵，避免複雜的流程獎勵設計。
- 在七個問答資料集上，相較各種 RAG 基準，Qwen2.5-7B 提升 41%、Qwen2.5-3B 提升 20%；並提供 RL 最佳化方法、模型選擇與回應長度動態的實證洞察。

**為什麼重要**：Search-R1 是 agent 發展史上「RL 訓練 agent 行為」浪潮（與 DeepSeek-R1 同期）的代表，把 ReAct 從「靠提示交織推理與檢索」推進到「用 RL 真正學會何時、如何檢索」，是檢索增強 agent 的新里程碑。

## 🇬🇧 English Summary

**Problem**: Acquiring external knowledge efficiently is essential for LLM reasoning and generation, but merely prompting reasoning-capable LLMs to use search engines at inference is often suboptimal—the model may not know how to interact optimally with the search engine.

**Approach**: Search-R1 extends RL to reasoning frameworks so the LLM learns to autonomously generate multiple search queries during step-by-step reasoning with real-time retrieval. It optimizes reasoning trajectories over multi-turn search interactions, uses retrieved token masking for stable RL training, and a simple outcome-based reward function.

**Key contributions**:
- An RL framework training LLMs to autonomously, multi-turn invoke search engines interleaved with reasoning.
- Retrieved token masking to stabilize RL training with real-time retrieval.
- A simple outcome-based reward, avoiding complex process-reward design.
- Across seven QA datasets, improves over RAG baselines by 41% (Qwen2.5-7B) and 20% (Qwen2.5-3B), with empirical insights on RL methods, model choice, and response length dynamics.

**Why it matters**: A flagship of the 2025 wave of RL-trained agent behavior (alongside DeepSeek-R1), Search-R1 advances ReAct from prompt-interleaved retrieval to RL-learned retrieval—a milestone for retrieval-augmented agents.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：04 LlamaIndex 文件工作流與 Search-R1 同屬「檢索增強」脈絡，差別在前者多為工作流／RAG 編排、後者用 RL 讓 agent 學會自主檢索；07 Self-Learning Agents 與 Search-R1 共享「用學習訊號讓 agent 自我精進」的核心理念；01 Trellis、15 debugging agents 等 coding/debug agent 也可借用其多輪工具呼叫的 RL 訓練思路提升工具使用能力。
- **同領域**：本資料夾中的 ReAct 是其推理+行動的概念前身；Search-R1 與 DeepSeek-R1 系列共享 RL 激發能力的時代背景。
