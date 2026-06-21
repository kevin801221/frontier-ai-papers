# DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset

> 領域：Robotics ▸ Sim2Real & Data（模擬遷移與資料）｜ arXiv [2403.12945](https://arxiv.org/abs/2403.12945) ｜ 發表 2024-03-19 ｜ [PDF](https://arxiv.org/pdf/2403.12945)

| 項目 | 內容 |
|------|------|
| 標題 | DROID: A Large-Scale In-The-Wild Robot Manipulation Dataset |
| 作者 | Alexander Khazatsky, Karl Pertsch, Suraj Nair, et al. |
| 發表 | 2024-03-19（arXiv 2403.12945） |
| 子領域 | Robotics ▸ Sim2Real & Data（大規模資料集、模擬、benchmark） |
| 一句話定位 | 2024-03｜野外大規模機器人操作資料集(DROID) |
| 連結 | [Abstract](https://arxiv.org/abs/2403.12945) ・ [PDF](https://arxiv.org/pdf/2403.12945) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：打造大型、多樣、高品質的機器人操作資料集，是邁向更強健泛化策略的關鍵踏腳石。但蒐集這類資料極具挑戰：在多樣環境中採集機器人操作資料牽涉物流與安全難題，且需大量硬體與人力投入。結果是，即便當今最通用的機器人策略，多半也只訓練於少數環境、場景與任務多樣性有限的資料上。

**方法**：作者提出 DROID(Distributed Robot Interaction Dataset)，由 50 位資料蒐集者在北美、亞洲、歐洲歷時 12 個月，跨 564 個場景與 84 種任務蒐集，包含 76k 條示範軌跡(共 350 小時互動資料)。

**關鍵貢獻**：
- 釋出 76k 軌跡、350 小時、564 場景、84 任務的野外(in-the-wild)多樣操作資料集。
- 證明以 DROID 訓練可帶來更高效能與更佳泛化能力。
- 全資料集、策略學習程式碼皆開源。
- 提供可重現機器人硬體配置的詳細指南，降低社群入門門檻。

**為什麼重要**：DROID 以「跨三大洲、真實多場景」的採集策略，補足既有資料集場景多樣性不足的缺口，是推進泛化操作策略的重要資料基礎建設。

## 🇬🇧 English Summary

**Problem**: Large, diverse, high-quality robot manipulation datasets are an important stepping stone toward more capable and robust policies, but creating them is hard: collecting data across diverse environments raises logistical and safety challenges and demands substantial hardware and human labour. As a result, even the most general policies today are mostly trained on data from a small number of environments with limited diversity.

**Approach**: The authors introduce DROID (Distributed Robot Interaction Dataset), with 76k demonstration trajectories (350 hours of interaction), collected across 564 scenes and 84 tasks by 50 data collectors in North America, Asia, and Europe over 12 months.

**Key contributions**:
- A diverse in-the-wild dataset of 76k trajectories / 350 hours / 564 scenes / 84 tasks.
- Demonstrated higher policy performance and improved generalization when trained with DROID.
- Open-sourced the full dataset, policy learning code, and a hardware setup guide.

**Why it matters**: DROID closes the scene-diversity gap of prior datasets through real, multi-continent collection, strengthening the data foundation for generalist manipulation.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Sim2Real & Data — 機器人學習的資料基礎與模擬遷移(Open X-Embodiment 為奠基)。
- **對轉職 Robotics Engineer 的價值**：理解野外資料採集的物流、安全與可重現硬體配置，是實務資料工程的核心能力。
- **與本專案關係**：DROID 的多樣真實軌跡可作為 VLA 與操作策略的高品質預訓練/微調語料，提升泛化。
