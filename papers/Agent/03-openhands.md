# OpenHands: An Open Platform for AI Software Developers as Generalist Agents

> 領域：Agent / Agentic AI ｜ arXiv [2407.16741](https://arxiv.org/abs/2407.16741) ｜ 發表 2024-07-23 ｜ [PDF](https://arxiv.org/pdf/2407.16741)

| 項目 | 內容 |
|------|------|
| 標題 | OpenHands: An Open Platform for AI Software Developers as Generalist Agents |
| 作者 | Xingyao Wang, Boxuan Li, Yufan Song, et al. |
| 發表 | 2024-07-23（arXiv 2407.16741） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2024｜開源 coding agent 平台 |
| 連結 | [Abstract](https://arxiv.org/abs/2407.16741) ・ [PDF](https://arxiv.org/pdf/2407.16741) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：軟體是人類最強大的工具，而隨著 LLM 進步，能與環境互動並造成改變的 AI agent 快速發展。但要打造能像人類開發者一樣「寫程式、操作命令列、瀏覽網頁」的通用型 agent，社群缺乏一個開放、安全且可擴展的開發平台。

**方法**：OpenHands（前身 OpenDevin）是一個開發強大、彈性 AI agent 的平台，讓 agent 以類似人類開發者的方式與世界互動。平台提供新 agent 的實作介面、可安全執行程式碼的沙箱化環境、多 agent 之間的協調，以及評測基準的整合。

**關鍵貢獻**：
- 提供統一平台，讓 agent 能寫程式、操作命令列、瀏覽網頁，扮演通用型軟體開發者。
- 內建沙箱化環境，確保程式碼執行的安全互動。
- 支援多 agent 協調與新 agent 的快速實作。
- 整合 SWE-bench、WebArena 等評測，於 15 項高難度任務上評估 agent；以寬鬆的 MIT 授權開源，社群貢獻者超過 188 人、提交逾 2,100 次。

**為什麼重要**：OpenHands 把 ReAct 的推理+行動迴圈與 AutoGen 的多 agent 協作，落地成一個可安全運行的工程平台，是 2024 年開源 coding agent 的代表，直接呼應 SWE-bench 設定的真實軟體工程評測目標。

## 🇬🇧 English Summary

**Problem**: As LLMs improve, AI agents that act on their environment are advancing fast, but the community lacked an open, safe, extensible platform to build generalist agents that develop software like humans—writing code, using a command line, and browsing the web.

**Approach**: OpenHands (formerly OpenDevin) is a platform for building powerful, flexible AI agents that interact with the world like a human developer. It supports implementing new agents, safe sandboxed environments for code execution, coordination among multiple agents, and integration of evaluation benchmarks.

**Key contributions**:
- A unified platform where agents write code, use the command line, and browse the web as generalist software developers.
- Sandboxed environments for safe code execution.
- Support for multi-agent coordination and rapid implementation of new agents.
- Integrates benchmarks like SWE-bench and WebArena, evaluating agents on 15 challenging tasks; released under MIT with 2.1K+ contributions from 188+ contributors.

**Why it matters**: OpenHands operationalizes ReAct's reason-act loop and AutoGen's multi-agent collaboration into a safe, engineered platform—a flagship 2024 open coding agent directly targeting SWE-bench's real-world SE evaluation.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：01 Trellis（AI coding agent 框架）與 15 debugging agents 與 OpenHands 高度同類——皆是讓 agent 寫程式、跑指令、修 bug 的工程化平台，OpenHands 的沙箱執行與 SWE-bench 整合可作為這兩者的參考實作；07 Self-Learning Agents 的能力提升可在此類平台上落地驗證；11 AG-UI 則可作為這類 coding agent 的前端互動層。
- **同領域**：本資料夾中的 SWE-bench 是 OpenHands 的核心評測基準；ReAct 提供其控制流程內核；AutoGen 提供其多 agent 協調思路。
