# Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot

> 領域：Robotics ▸ Sim2Real & Data（模擬遷移與資料）｜ arXiv [2601.02078](https://arxiv.org/abs/2601.02078) ｜ 發表 2026-01-05 ｜ [PDF](https://arxiv.org/pdf/2601.02078)

| 項目 | 內容 |
|------|------|
| 標題 | Genie Sim 3.0 : A High-Fidelity Comprehensive Simulation Platform for Humanoid Robot |
| 作者 | Chenghao Yin, Da Huang, Di Yang, et al. |
| 發表 | 2026-01-05（arXiv 2601.02078） |
| 子領域 | Robotics ▸ Sim2Real & Data（大規模資料集、模擬、benchmark） |
| 一句話定位 | 2026-01｜高擬真綜合機器人學習模擬平台(Genie Sim 3.0) |
| 連結 | [Abstract](https://arxiv.org/abs/2601.02078) ・ [PDF](https://arxiv.org/pdf/2601.02078) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：強健且可泛化的機器人學習模型，關鍵取決於大規模多樣訓練資料與可靠評測基準。但在真實世界蒐集資料成本高昂、難以擴展；而現有模擬基準常見「碎片化、範圍狹窄、擬真度不足」等問題，難以支撐有效的 sim-to-real 遷移。

**方法**：作者提出 Genie Sim 3.0，一個統一的機器人操作模擬平台。其中 Genie Sim Generator 是由大型語言模型(LLM)驅動的工具，能依自然語言指令建構高擬真場景，強項在於快速且多維度的泛化，支撐可擴展的資料蒐集與穩健的策略評估。並首創以 LLM 進行自動化評測的基準：用 LLM 大量生成評測場景，再以視覺-語言模型(VLM)建立自動化評估管線。

**關鍵貢獻**：
- 提出統一模擬平台，並以 LLM 驅動的 Generator 依自然語言生成高擬真場景。
- 首創 LLM 生成評測場景 + VLM 自動評估的 benchmark 管線。
- 開源逾 10,000 小時、橫跨 200 多項任務的合成資料集。
- 系統性實驗驗證開源資料集具備穩健的 zero-shot sim-to-real 遷移能力。

**為什麼重要**：它證明在受控條件下，合成資料可作為真實資料的有效替代來支撐可擴展的策略訓練，並把 LLM/VLM 引入自動化評測，為 sim-to-real 的資料與基準建設提供新範式。

## 🇬🇧 English Summary

**Problem**: Robust, generalizable robot learning hinges on large-scale diverse training data and reliable evaluation benchmarks. Collecting data in the physical world is prohibitively costly and hard to scale, while prevailing simulation benchmarks suffer from fragmentation, narrow scope, or insufficient fidelity for effective sim-to-real transfer.

**Approach**: The authors introduce Genie Sim 3.0, a unified simulation platform for robotic manipulation. Its Genie Sim Generator is an LLM-powered tool that builds high-fidelity scenes from natural language instructions, enabling rapid, multi-dimensional generalization for scalable data collection and robust evaluation. They also introduce the first benchmark to apply LLMs for automated evaluation — using an LLM to mass-generate scenarios and a Vision-Language Model (VLM) for an automated assessment pipeline.

**Key contributions**:
- A unified simulation platform with an LLM-driven generator producing high-fidelity scenes from natural language.
- The first LLM-generated, VLM-assessed automated evaluation benchmark.
- An open-source dataset of 10,000+ hours of synthetic data across 200+ tasks.
- Experiments validating robust zero-shot sim-to-real transfer from the open-source data.

**Why it matters**: It shows synthetic data can effectively substitute for real-world data under controlled conditions for scalable policy training, and brings LLM/VLM into automated benchmarking — a new paradigm for sim-to-real data and evaluation.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Sim2Real & Data — 機器人學習的資料基礎與模擬遷移(Open X-Embodiment 為奠基)。
- **對轉職 Robotics Engineer 的價值**：掌握高擬真模擬、合成資料生成與 LLM/VLM 自動評測，是低成本擴展資料與驗證策略的關鍵工程力。
- **與本專案關係**：Genie Sim 3.0 的合成資料與自動 benchmark 可低成本餵養並評估 VLA/操作策略，補足真實資料採集的瓶頸。
