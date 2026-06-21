# DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning

> 領域：LLM ｜ arXiv [2501.12948](https://arxiv.org/abs/2501.12948) ｜ 發表 2025-01-22 ｜ [PDF](https://arxiv.org/pdf/2501.12948)

| 項目 | 內容 |
|------|------|
| 標題 | DeepSeek-R1: Incentivizing Reasoning Capability in LLMs via Reinforcement Learning |
| 作者 | DeepSeek-AI, Daya Guo, Dejian Yang, et al. |
| 發表 | 2025-01-22（arXiv 2501.12948） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2025-01｜以純 RL 激發推理能力，開創 reasoning model 浪潮 |
| 連結 | [Abstract](https://arxiv.org/abs/2501.12948) ・ [PDF](https://arxiv.org/pdf/2501.12948) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：通用推理長期以來是人工智慧的重大挑戰。雖然大語言模型搭配思維鏈（chain-of-thought）提示已在基礎推理任務取得進展，但這些成果高度依賴大量人工標註的推理示範資料，且面對更複雜的問題時能力仍顯不足。

**方法**：本研究提出一套純強化學習（pure RL）框架，無需人工標註的推理軌跡，直接激勵模型發展出推理能力。在此框架下，模型會自發演化出進階推理模式，例如自我反思、驗證與動態策略調整。

**關鍵貢獻**：
- 證明 LLM 的推理能力可透過純 RL 激發，免除對人工示範資料的依賴。
- 觀察到自我反思、驗證、動態策略調整等進階推理行為的「自發湧現」。
- 在數學、程式競賽、STEM 等可驗證任務上，表現超越傳統以人工示範監督學習訓練的模型。
- 提出可系統性地將大模型的湧現推理模式蒸餾、用以提升小模型推理能力。

**為什麼重要**：DeepSeek-R1 在 2025 年初點燃了 reasoning model 浪潮，證明「不靠人工示範、只靠 RL」即可逼出強推理能力，深刻影響後續開源與閉源推理模型的訓練範式。

## 🇬🇧 English Summary

**Problem**: General reasoning is a long-standing challenge in AI. While LLMs with chain-of-thought prompting have succeeded on foundational reasoning, this success relies heavily on extensive human-annotated demonstrations, and capabilities remain insufficient for more complex problems.

**Approach**: The authors show reasoning abilities can be incentivized through pure reinforcement learning, eliminating the need for human-labeled reasoning trajectories. The RL framework drives the emergent development of advanced reasoning patterns.

**Key contributions**:
- Demonstrates LLM reasoning can be elicited via pure RL without human demonstrations.
- Observes emergent reasoning patterns: self-reflection, verification, dynamic strategy adaptation.
- Achieves superior performance on verifiable tasks (math, coding competitions, STEM) versus supervised counterparts.
- Shows emergent patterns can be harnessed to guide and improve smaller models.

**Why it matters**: R1 ignited the 2025 reasoning-model wave, proving RL alone can unlock strong reasoning and reshaping how both open and closed models are trained.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability — R1 開創的「RL 激發推理」是本地推理模型與深度研究 agent 的核心能力來源，理解其原理有助於選型本地推理模型。
- **同領域**：與 03 Kimi k1.5 同為 2025-01 對標 o1 的 RL 推理路線；其純 RL 思路也是 02 Qwen3 thinking 模式與 05 OLMo 2 RLVR 後訓練的重要參照。
