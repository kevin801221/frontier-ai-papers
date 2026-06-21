# ReAct: Synergizing Reasoning and Acting in Language Models

> 領域：Agent / Agentic AI ｜ arXiv [2210.03629](https://arxiv.org/abs/2210.03629) ｜ 發表 2022-10-06 ｜ [PDF](https://arxiv.org/pdf/2210.03629)

| 項目 | 內容 |
|------|------|
| 標題 | ReAct: Synergizing Reasoning and Acting in Language Models |
| 作者 | Shunyu Yao, Jeffrey Zhao, Dian Yu, et al. |
| 發表 | 2022-10-06（arXiv 2210.03629） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2022｜推理+行動交織，agent 範式奠基(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2210.03629) ・ [PDF](https://arxiv.org/pdf/2210.03629) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：在 ReAct 之前，大型語言模型的「推理」（如 chain-of-thought 思維鏈）與「行動」（如產生動作計畫、呼叫外部工具）一直被當作兩個獨立主題分開研究。純推理容易產生幻覺與錯誤累積，純行動則缺乏規劃與自我修正能力。

**方法**：ReAct 讓 LLM 以交錯（interleaved）方式同時生成「推理軌跡」與「任務行動」。推理幫助模型推導、追蹤、更新行動計畫並處理例外；行動則讓模型能與外部來源（如知識庫、環境）互動以取得新資訊，形成「思考→行動→觀察」的循環。

**關鍵貢獻**：
- 首創推理與行動交織的提示範式，奠定現代 agent 的基本骨架。
- 在問答（HotpotQA）與事實查核（Fever）上，透過呼叫簡單的 Wikipedia API 緩解了思維鏈的幻覺與錯誤傳播問題。
- 在 ALFWorld、WebShop 兩個互動決策基準上，僅用一兩個 in-context 範例就分別以絕對成功率 +34%、+10% 超越模仿學習與強化學習方法。
- 產生人類可讀、可解釋的解題軌跡，提升可信度。

**為什麼重要**：ReAct 是 agentic AI 的奠基經典，後續 AutoGen、OpenHands、Search-R1 乃至今日所有「工具呼叫型」智能體都建立在這個「推理+行動」迴圈之上。

## 🇬🇧 English Summary

**Problem**: Reasoning (chain-of-thought) and acting (action plan generation, tool calls) in LLMs had been studied separately. Pure reasoning suffers from hallucination and error propagation, while pure acting lacks planning and self-correction.

**Approach**: ReAct prompts an LLM to generate reasoning traces and task-specific actions in an interleaved manner. Reasoning traces help induce, track, and update plans and handle exceptions; actions let the model interface with external sources (knowledge bases, environments) to gather information, forming a thought-action-observation loop.

**Key contributions**:
- Introduces the interleaved reason-and-act paradigm that became the backbone of modern agents.
- On HotpotQA and Fever, interacting with a simple Wikipedia API overcomes CoT hallucination and error propagation.
- On ALFWorld and WebShop, outperforms imitation/RL methods by +34% and +10% absolute success rate using only one or two in-context examples.
- Produces interpretable, human-like trajectories that improve trustworthiness.

**Why it matters**: ReAct is the founding work of agentic AI; nearly every tool-using agent since builds on its reason-act loop.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：01 Trellis（AI coding agent 框架）、04 LlamaIndex 文件工作流、07 Self-Learning Agents、11 AG-UI、15 debugging agents 全部仰賴 ReAct 的「思考→行動→觀察」迴圈作為基礎控制流程；debugging agents 與 coding agent 尤其直接套用此範式串接工具與環境回饋。
- **同領域**：本資料夾中的 AutoGen（多智能體對話）、OpenHands（coding agent 平台）、Search-R1（RL 訓練檢索 agent）皆可視為 ReAct 範式的延伸與工程化。
