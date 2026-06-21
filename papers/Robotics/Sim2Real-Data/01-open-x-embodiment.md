# Open X-Embodiment: Robotic Learning Datasets and RT-X Models

> 領域：Robotics ▸ Sim2Real & Data（模擬遷移與資料）｜ arXiv [2310.08864](https://arxiv.org/abs/2310.08864) ｜ 發表 2023-10-13 ｜ [PDF](https://arxiv.org/pdf/2310.08864)

| 項目 | 內容 |
|------|------|
| 標題 | Open X-Embodiment: Robotic Learning Datasets and RT-X Models |
| 作者 | Open X-Embodiment Collaboration, Abby O'Neill, Abdul Rehman, et al. |
| 發表 | 2023-10-13（arXiv 2310.08864） |
| 子領域 | Robotics ▸ Sim2Real & Data（大規模資料集、模擬、benchmark） |
| 一句話定位 | 2023-10｜跨機構大規模機器人資料集與 RT-X 模型(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2310.08864) ・ [PDF](https://arxiv.org/pdf/2310.08864) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：在 NLP 與電腦視覺領域，以大型多樣資料預訓練的通用骨幹模型已成為眾多下游應用的起點。但在機器人領域，慣例仍是「每個應用、每台機器人、甚至每個環境都訓練一個獨立模型」。能否改為訓練一個可高效適應新機器人、新任務、新環境的通用跨機器人(X-robot)策略？

**方法**：本文集結 21 個機構合作、橫跨 22 種不同機器人所蒐集的資料，整理成標準化格式的資料集，涵蓋 527 種技能(160,266 個任務)。基於這份資料訓練出高容量模型 RT-X。

**關鍵貢獻**：
- 建立統一標準資料格式的跨機構大規模機器人操作資料集(22 種機器人、527 技能)。
- 提出 RT-X 模型，證明單一高容量模型能在多機器人間產生正向遷移。
- 實驗顯示借用其他平台經驗可提升多台機器人的能力。
- 作為機器人通用策略的奠基之作，開啟資料整合與泛化研究方向。

**為什麼重要**：這是機器人領域邁向「基礎模型」整合的里程碑與奠基作，首度大規模驗證跨形態正向遷移的可行性，奠定後續 VLA 與通用操作策略的資料基礎。

## 🇬🇧 English Summary

**Problem**: In NLP and computer vision, general pretrained backbones trained on large diverse data serve as a starting point for many applications. In robotics, the convention is still to train a separate model per application, per robot, and even per environment. Can we instead train a generalist X-robot policy that adapts efficiently to new robots, tasks, and environments?

**Approach**: The authors assemble a dataset from 22 different robots, collected through a collaboration of 21 institutions, in standardized data formats, demonstrating 527 skills (160,266 tasks). On this data they train a high-capacity model called RT-X.

**Key contributions**:
- A standardized, cross-institution large-scale robot manipulation dataset (22 robots, 527 skills).
- The RT-X model, exhibiting positive transfer across multiple robots.
- Evidence that leveraging experience from other platforms improves the capabilities of individual robots.

**Why it matters**: A foundational milestone toward consolidated "foundation models" in robotics, providing the data substrate for later VLA and generalist manipulation work.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Sim2Real & Data — 機器人學習的資料基礎與模擬遷移(Open X-Embodiment 為奠基)。
- **對轉職 Robotics Engineer 的價值**：理解跨形態資料標準化與正向遷移，是大規模資料工程的入門必修。
- **與本專案關係**：這份跨機構資料集是 VLA 與通用操作策略的共同預訓練底座，餵養後續多數機器人基礎模型。
