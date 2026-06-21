# SWE-bench: Can Language Models Resolve Real-World GitHub Issues?

> 領域：Agent / Agentic AI ｜ arXiv [2310.06770](https://arxiv.org/abs/2310.06770) ｜ 發表 2023-10-10 ｜ [PDF](https://arxiv.org/pdf/2310.06770)

| 項目 | 內容 |
|------|------|
| 標題 | SWE-bench: Can Language Models Resolve Real-World GitHub Issues? |
| 作者 | Carlos E. Jimenez, John Yang, Alexander Wettig, et al. |
| 發表 | 2023-10-10（arXiv 2310.06770） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2023｜真實 GitHub issue 的 agent 評測基準 |
| 連結 | [Abstract](https://arxiv.org/abs/2310.06770) ・ [PDF](https://arxiv.org/pdf/2310.06770) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：LLM 進步速度已超越我們有效評估它們的能力。傳統的程式生成測試太簡單，無法反映真實軟體工程的複雜度，社群需要一個豐富、可持續、具挑戰性的測試場域來衡量下一代模型的能力前沿。

**方法**：SWE-bench 是一個評測框架，收錄 2,294 個軟體工程問題，全部取自 12 個熱門 Python 倉庫的真實 GitHub issue 與其對應的 pull request。給定一個程式碼庫與一段 issue 描述，模型須編輯程式碼庫來解決該 issue；這通常需要跨多個函式、類別甚至檔案協調修改、與執行環境互動、處理極長的上下文並進行遠超傳統程式生成的複雜推理。

**關鍵貢獻**：
- 建立以真實 GitHub issue／PR 為基礎、共 2,294 題的軟體工程評測基準。
- 任務要求跨函式、類別、檔案的協調修改與環境互動，貼近真實開發。
- 提供 fine-tuned 的 SWE-Llama 作為基線模型。
- 揭示當時頂尖模型的巨大落差：表現最好的 Claude 2 僅能解決 1.96% 的 issue，凸顯真實軟體工程的難度。

**為什麼重要**：SWE-bench 是 agent 領域的奠基性評測基準，定義了「coding agent」要追求的真實目標，幾乎所有後續 coding agent（含 OpenHands、Devin 類系統）都以它為標竿，推動模型走向更實用、更自主的方向。

## 🇬🇧 English Summary

**Problem**: LLMs have outpaced our ability to evaluate them. Traditional code-generation tests are too easy to capture real software engineering complexity; the community needs a rich, sustainable, challenging testbed for the frontier of model capabilities.

**Approach**: SWE-bench is an evaluation framework of 2,294 software engineering problems drawn from real GitHub issues and their pull requests across 12 popular Python repositories. Given a codebase and an issue description, a model must edit the codebase to resolve it—often requiring coordinated changes across functions, classes, and files, interaction with execution environments, very long contexts, and complex reasoning.

**Key contributions**:
- A benchmark of 2,294 SE tasks grounded in real GitHub issues and PRs.
- Tasks demand coordinated multi-function, multi-file edits and environment interaction, mirroring real development.
- Provides a fine-tuned baseline model, SWE-Llama.
- Reveals a large gap: the best model, Claude 2, resolves only 1.96% of issues, underscoring the difficulty.

**Why it matters**: SWE-bench is a foundational benchmark for the agent field, defining the real-world target for coding agents. Nearly every later coding agent (OpenHands, Devin-style systems) measures against it, pushing models toward more practical, autonomous behavior.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：01 Trellis（AI coding agent 框架）與 15 debugging agents 都以「解決真實程式問題／修 bug」為目標，SWE-bench 正是衡量這類 agent 成效的標準基準；07 Self-Learning Agents 的自我精進效果可用 SWE-bench 量化；04 LlamaIndex 文件工作流、11 AG-UI 雖非直接以此評測，但在建構 coding agent 產品時 SWE-bench 分數常作為能力對外溝通的指標。
- **同領域**：本資料夾中的 OpenHands 直接整合 SWE-bench 作為評測；ReAct、AutoGen 提供被評測 agent 的底層推理與協作機制。
