# Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots

> 領域：Robotics ▸ Manipulation（操作）｜ arXiv [2402.10329](https://arxiv.org/abs/2402.10329) ｜ 發表 2024-02-15 ｜ [PDF](https://arxiv.org/pdf/2402.10329)

| 項目 | 內容 |
|------|------|
| 標題 | Universal Manipulation Interface: In-The-Wild Robot Teaching Without In-The-Wild Robots |
| 作者 | Cheng Chi, Zhenjia Xu, Chuer Pan, et al. |
| 發表 | 2024-02-15（arXiv 2402.10329） |
| 子領域 | Robotics ▸ Manipulation（機器人操作與抓取） |
| 一句話定位 | 2024-02｜手持夾爪野外採資料、免機器人教學的通用介面 UMI(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2402.10329) ・ [PDF](https://arxiv.org/pdf/2402.10329) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：要讓機器人學會多樣操作技能,通常得在真實機器人上昂貴地採集示範資料。如何在「野外」直接用人類示範,並把技能轉移成可部署的機器人策略,是一大瓶頸。

**方法**：本文提出 Universal Manipulation Interface(UMI),一套資料採集與策略學習框架,讓技能能從野外人類示範直接轉移到可部署的機器人策略。UMI 採用手持夾爪搭配精心的介面設計,實現可攜、低成本且資訊豐富的資料採集,涵蓋具挑戰性的雙手與動態操作。為了讓策略可部署,UMI 設計了策略介面,包含推論時延遲匹配與相對軌跡動作表示,使學到的策略具備硬體無關性、可跨多種機器人平台部署。

**關鍵貢獻**：
- 以手持夾爪在野外採集人類示範,免去「野外機器人」的需求。
- 推論時延遲匹配與相對軌跡動作表示,使策略硬體無關、跨平台可部署。
- 僅靠更換訓練資料,即解鎖零樣本可泛化的動態、雙手、精密與長時序行為。
- 完整開源軟硬體系統,降低社群採集操作資料的門檻。

**為什麼重要**：UMI 是操作資料採集的奠基性工作,把「人類示範 → 機器人策略」的成本與門檻大幅降低,成為可擴展操作學習的重要基礎建設,屬必讀。

## 🇬🇧 English Summary

**Problem**: Teaching robots diverse manipulation skills usually requires costly demonstrations on real robots; transferring in-the-wild human demonstrations into deployable robot policies remains a key bottleneck.

**Approach**: The paper presents UMI, a data-collection and policy-learning framework that transfers skills directly from in-the-wild human demonstrations to deployable robot policies. UMI uses hand-held grippers with careful interface design for portable, low-cost, information-rich collection of challenging bimanual and dynamic demonstrations. Its policy interface adds inference-time latency matching and a relative-trajectory action representation, making learned policies hardware-agnostic and deployable across platforms.

**Key contributions**:
- Hand-held grippers enable in-the-wild human data collection without in-the-wild robots.
- Latency matching and relative-trajectory actions yield hardware-agnostic, cross-platform policies.
- Unlocks zero-shot generalizable dynamic, bimanual, precise, and long-horizon behaviors by only changing training data.
- Fully open-sourced hardware and software system.

**Why it matters**: A foundational work in manipulation data collection, UMI drastically lowers the cost and barrier of going from human demos to robot policies, becoming key infrastructure for scalable manipulation learning — essential reading.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Manipulation — 機器人操作/抓取。Diffusion Policy 與 UMI 是此領域奠基必讀。
- **對轉職 Robotics Engineer 的價值**：理解可攜式資料採集與跨本體部署,是打造可擴展操作資料管線的關鍵技能。
- **與本專案關係**：UMI 產出的低成本人類示範資料,正是訓練 VLA 與世界模型操作策略的重要資料來源。
