# GR-Dexter Technical Report

> 領域：Robotics ▸ Manipulation（操作）｜ arXiv [2512.24210](https://arxiv.org/abs/2512.24210) ｜ 發表 2025-12-30 ｜ [PDF](https://arxiv.org/pdf/2512.24210)

| 項目 | 內容 |
|------|------|
| 標題 | GR-Dexter Technical Report |
| 作者 | Ruoshi Wen, Guangzeng Chen, Zhongren Cui, et al. |
| 發表 | 2025-12-30（arXiv 2512.24210） |
| 子領域 | Robotics ▸ Manipulation（機器人操作與抓取） |
| 一句話定位 | 2025-12｜雙手靈巧手 VLA 的軟硬體資料整合框架(GR-Dexter) |
| 連結 | [Abstract](https://arxiv.org/abs/2512.24210) ・ [PDF](https://arxiv.org/pdf/2512.24210) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：視覺-語言-動作(VLA)模型已能做語言條件、長時序的機器人操作,但多數系統只支援夾爪。要把 VLA 策略擴展到具高自由度靈巧手的雙手機器人,會面臨動作空間爆炸、手-物頻繁遮擋,以及真實機器人資料採集昂貴等挑戰。

**方法**：本文提出 GR-Dexter,一個面向雙手靈巧手機器人、以 VLA 為核心的通用操作「軟硬體-模型-資料」整體框架。其作法結合三個面向:設計一隻精巧的 21 自由度機械手;打造直覺的雙手遙操作系統以採集真實機器人資料;以及一套訓練配方,將遙操作機器人軌跡,與大規模視覺-語言資料、精心篩選的跨本體資料結合運用。

**關鍵貢獻**：
- 提出 hardware-model-data 整體框架,把 VLA 通用操作擴展到雙手靈巧手機器人。
- 設計緊湊的 21 自由度機械手與直覺的雙手遙操作資料採集系統。
- 訓練配方融合遙操作軌跡、大規模視覺-語言資料與跨本體資料。
- 在長時序日常操作與可泛化 pick-and-place 上有強 in-domain 表現,並對未見物件與未見指令更穩健。

**為什麼重要**：GR-Dexter 系統性地解決靈巧手 VLA 的軟硬體與資料瓶頸,是邁向通用靈巧手機器人操作的實用一步,展示 VLA 從夾爪走向高自由度雙手的可行路徑。

## 🇬🇧 English Summary

**Problem**: VLA models enable language-conditioned, long-horizon manipulation, but most systems are limited to grippers. Scaling VLA policies to bimanual robots with high-DoF dexterous hands faces an expanded action space, frequent hand-object occlusions, and the cost of collecting real-robot data.

**Approach**: The paper presents GR-Dexter, a holistic hardware-model-data framework for VLA-based generalist manipulation on a bimanual dexterous-hand robot. It combines a compact 21-DoF robotic hand, an intuitive bimanual teleoperation system for real-robot data collection, and a training recipe that leverages teleoperated trajectories together with large-scale vision-language data and carefully curated cross-embodiment datasets.

**Key contributions**:
- A hardware-model-data framework extending VLA generalist manipulation to bimanual dexterous-hand robots.
- A compact 21-DoF robotic hand and an intuitive bimanual teleoperation data-collection system.
- A training recipe fusing teleoperated trajectories, large-scale vision-language data, and cross-embodiment data.
- Strong in-domain performance on long-horizon everyday manipulation and pick-and-place, with improved robustness to unseen objects and instructions.

**Why it matters**: GR-Dexter systematically tackles the hardware and data bottlenecks of dexterous-hand VLA, offering a practical step toward generalist dexterous-hand manipulation and showing how VLA can move from grippers to high-DoF bimanual hands.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Manipulation — 機器人操作/抓取。Diffusion Policy 與 UMI 是此領域奠基必讀。
- **對轉職 Robotics Engineer 的價值**：理解靈巧手硬體、遙操作資料採集與 VLA 訓練配方的整合,是進入通用操作系統開發的關鍵能力。
- **與本專案關係**：GR-Dexter 直接把 VLA 操作策略落地到雙手靈巧手,展示操作策略如何被 VLA 整合並擴展到高自由度本體。
