# AgiBot World Colosseo: A Large-scale Manipulation Platform for Scalable and Intelligent Embodied Systems

> 領域：Robotics ▸ Sim2Real & Data（模擬遷移與資料）｜ arXiv [2503.06669](https://arxiv.org/abs/2503.06669) ｜ 發表 2025-03-09 ｜ [PDF](https://arxiv.org/pdf/2503.06669)

| 項目 | 內容 |
|------|------|
| 標題 | AgiBot World Colosseo: A Large-scale Manipulation Platform for Scalable and Intelligent Embodied Systems |
| 作者 | AgiBot-World-Contributors, Qingwen Bu, Jisong Cai, et al. |
| 發表 | 2025-03-09（arXiv 2503.06669） |
| 子領域 | Robotics ▸ Sim2Real & Data（大規模資料集、模擬、benchmark） |
| 一句話定位 | 2025-03｜智元 AgiBot 大規模操作資料平台 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.06669) ・ [PDF](https://arxiv.org/pdf/2503.06669) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：如何用可擴展的機器人資料，解決通用機器人操作在真實世界中遭遇的挑戰？既有資料集在規模上仍受限，難以支撐通用智慧的訓練需求。

**方法**：作者提出 AgiBot World，一個大規模平台，涵蓋超過 100 萬條軌跡、217 種任務、五種部署場景，資料規模較既有資料集提升一個數量級。透過標準化採集流程搭配人類在環(human-in-the-loop)驗證，確保高品質與多樣化分布；且可從夾爪延伸到靈巧手與視覺-觸覺感測器。基於資料，提出通用策略 Genie Operator-1(GO-1)，運用潛在動作表徵最大化資料利用率。

**關鍵貢獻**：
- 釋出超過 100 萬軌跡、217 任務、5 場景的大規模操作資料平台(規模提升一個數量級)。
- 標準化採集 + 人類在環驗證，並可擴展至靈巧手與視覺-觸覺感測。
- 提出 GO-1 通用策略，展現可預測的資料規模化效能。
- 在 in-domain 與 OOD 場景，預訓練效能較 Open X-Embodiment 平均提升 30%；複雜任務成功率逾 60%，較先前 RDT 高出 32%。

**為什麼重要**：AgiBot World 把資料規模推進一個數量級並開源資料、工具與模型，推動大規模高品質機器人資料的普及化，是通用具身智慧的重要基礎建設。

## 🇬🇧 English Summary

**Problem**: How can scalable robot data address the real-world challenges of generalized robotic manipulation, given that existing datasets remain limited in scale for training general-purpose intelligence?

**Approach**: The authors introduce AgiBot World, a large-scale platform with over 1 million trajectories across 217 tasks in five deployment scenarios — an order-of-magnitude increase over existing datasets. A standardized collection pipeline with human-in-the-loop verification ensures quality and diversity, and the platform extends from grippers to dexterous hands and visuo-tactile sensors. On top of this data, they introduce Genie Operator-1 (GO-1), a generalist policy using latent action representations to maximize data utilization.

**Key contributions**:
- A 1M+ trajectory, 217-task, 5-scenario manipulation platform with an order-of-magnitude scale increase.
- Standardized collection plus human-in-the-loop verification, extensible to dexterous hands and visuo-tactile sensing.
- GO-1 generalist policy with predictable performance scaling; +30% over Open X-Embodiment pre-training (in-domain and OOD), >60% success on complex tasks, +32% over prior RDT.

**Why it matters**: By scaling data an order of magnitude and open-sourcing the dataset, tools, and models, AgiBot World helps democratize large-scale, high-quality robot data for scalable embodied intelligence.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Sim2Real & Data — 機器人學習的資料基礎與模擬遷移(Open X-Embodiment 為奠基)。
- **對轉職 Robotics Engineer 的價值**：理解資料規模化、人類在環驗證與靈巧手/觸覺擴展，是打造產線級資料平台的核心。
- **與本專案關係**：AgiBot World 提供百萬級軌跡語料與 GO-1 通用策略，可直接餵養 VLA 與長程操作模型的預訓練。
