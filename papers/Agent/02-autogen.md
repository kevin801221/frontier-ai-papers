# AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation

> 領域：Agent / Agentic AI ｜ arXiv [2308.08155](https://arxiv.org/abs/2308.08155) ｜ 發表 2023-08-16 ｜ [PDF](https://arxiv.org/pdf/2308.08155)

| 項目 | 內容 |
|------|------|
| 標題 | AutoGen: Enabling Next-Gen LLM Applications via Multi-Agent Conversation |
| 作者 | Qingyun Wu, Gagan Bansal, Jieyu Zhang, et al. |
| 發表 | 2023-08-16（arXiv 2308.08155） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2023｜多智能體對話框架奠基 |
| 連結 | [Abstract](https://arxiv.org/abs/2308.08155) ・ [PDF](https://arxiv.org/pdf/2308.08155) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：單一 LLM agent 在處理複雜任務時，能力與彈性都有限。如何讓開發者用一套通用基礎設施，組裝多個可協作、可定制的 agent 來分工解決問題，是 2023 年 agent 工程化的關鍵缺口。

**方法**：AutoGen 是一個開源框架，讓開發者透過「多個能彼此對話的 agent」來建構 LLM 應用。每個 agent 都可定制、可對話，並能以不同模式運作，靈活組合 LLM、人類輸入與工具。agent 之間的互動行為可用自然語言或程式碼來定義，藉此編排出各種對話模式以對應不同應用。

**關鍵貢獻**：
- 提出「conversable agent（可對話 agent）」抽象，把多 agent 協作統一為對話訊息的交換。
- 支援 LLM、人類（human-in-the-loop）與工具三者任意組合的運作模式。
- 允許用自然語言或程式碼靈活定義對話流程與互動行為，作為通用基礎設施。
- 以數學、程式、問答、作業研究、線上決策、娛樂等多領域實例驗證框架有效性。

**為什麼重要**：AutoGen 與 ReAct 同為 agent 範式的奠基之作，差別在於它把焦點從「單一 agent 的推理+行動」推進到「多 agent 協作與編排」，深刻影響後續所有多智能體框架（含 CrewAI、LangGraph 等）的設計。

## 🇬🇧 English Summary

**Problem**: A single LLM agent is limited in capability and flexibility for complex tasks. Developers lacked generic infrastructure to compose multiple cooperating, customizable agents.

**Approach**: AutoGen is an open-source framework for building LLM applications via multiple agents that converse with each other. Agents are customizable and conversable, can operate in modes combining LLMs, human inputs, and tools, and their interaction behaviors can be programmed in natural language or code to define flexible conversation patterns.

**Key contributions**:
- Introduces the "conversable agent" abstraction, unifying multi-agent collaboration as message exchange.
- Supports flexible modes mixing LLMs, human-in-the-loop input, and tools.
- Lets developers define conversation flows and interaction behavior via natural language or code as generic infrastructure.
- Demonstrates effectiveness across math, coding, QA, operations research, online decision-making, and entertainment.

**Why it matters**: Alongside ReAct, AutoGen is a founding agent work, shifting focus from single-agent reason-act to multi-agent collaboration and orchestration, shaping nearly all later multi-agent frameworks.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：01 Trellis（AI coding agent 框架）、04 LlamaIndex 文件工作流、07 Self-Learning Agents、11 AG-UI、15 debugging agents 之中，凡涉及多 agent 分工與協調（如 coding agent 與 reviewer/debugger 分工、文件工作流的多步編排）皆延續 AutoGen 的多智能體對話思路；AG-UI 也可視為把這類 agent 互動暴露給前端使用者的介面層。
- **同領域**：本資料夾中的 ReAct 提供單 agent 的推理+行動內核，AutoGen 則是把多個此類 agent 編排在一起；OpenHands 進一步在多 agent 協作上加入沙箱化程式執行。
