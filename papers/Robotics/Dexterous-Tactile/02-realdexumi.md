# RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning

> 領域：Robotics ▸ Dexterous/Tactile（靈巧手與觸覺）｜ arXiv [2606.06033](https://arxiv.org/abs/2606.06033) ｜ 發表 2026-06-04 ｜ [PDF](https://arxiv.org/pdf/2606.06033)

| 項目 | 內容 |
|------|------|
| 標題 | RealDexUMI: A Wearable Universal Manipulation Interface for Dexterous Robot Learning |
| 作者 | Chaoyi Xu, Yixuan Jiang, Jiahui Huan, et al. |
| 發表 | 2026-06-04（arXiv 2606.06033） |
| 子領域 | Robotics ▸ Dexterous/Tactile（靈巧手操作與觸覺感測） |
| 一句話定位 | 2026-06｜整合觸覺的穿戴式通用操作介面(RealDexUMI) |
| 連結 | [Abstract](https://arxiv.org/abs/2606.06033) ・ [PDF](https://arxiv.org/pdf/2606.06033) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：學習靈巧操作需要「能保留精細手-物互動、又能在部署時直接執行」的示範資料。但既有流程要嘛因為 retargeting（重定向）或本體轉換而喪失可部署的靈巧度,要嘛依賴機器人專屬的遙操作,成本高、難以規模化,且常缺乏直覺、接觸感知的控制方式來蒐集靈巧資料。

**方法**：作者提出 RealDexUMI,一套穿戴式通用操作介面,核心是「共享的靈巧末端執行器模組」——整合輕量靈巧手、手內視覺與指尖觸覺感測。手掌側的同構（isomorphic）遙操作手套把人手手指輸入映射到機器手關節指令,達成即時、免重定向、直覺且精準的手部控制。由於蒐集端與部署端共用同一隻手與感測模組,資料具有「零落差末端執行器」特性:手內觀測、觸覺訊號、接觸與手部動作在採集與部署之間完全對齊。

**關鍵貢獻**：
- 穿戴式通用操作介面,以共享靈巧末端模組整合手內視覺與指尖觸覺。
- 同構遙操作手套,免重定向、即時直覺映射人手到機器手。
- 「零落差」資料:採集與部署的觀測/觸覺/接觸/動作完全匹配。
- 八項真機任務（精細、接觸密集、長程、雙手）平均成功率 88.75%,可泛化到未見初始姿態並跨三種本體遷移。

**為什麼重要**：它從資料端解決了靈巧操作最痛的 retargeting 落差,讓觸覺與接觸資訊在訓練/部署一致,大幅提升示範資料的可用性與可規模化。

## 🇬🇧 English Summary

**Problem**: Dexterous manipulation needs demonstrations that preserve fine hand-object interaction yet stay executable at deployment. Existing pipelines either lose deployable dexterity through retargeting or embodiment conversion, or depend on costly robot-specific teleoperation that lacks intuitive, contact-aware control for data collection.

**Approach**: RealDexUMI is a wearable universal manipulation interface built around a shared dexterous end-effector module integrating a lightweight dexterous hand, in-hand vision, and fingertip tactile sensing. A palm-side isomorphic teleoperation glove maps human finger inputs to robot-hand joint commands for real-time, retargeting-free, precise control. Sharing the hand and sensing modules yields zero-gap end-effector data with matched in-hand observations, tactile signals, contacts, and actions between collection and deployment.

**Key contributions**:
- A wearable universal interface with shared dexterous end-effector, in-hand vision, and fingertip touch.
- An isomorphic glove enabling retargeting-free, intuitive human-to-robot hand mapping.
- Zero-gap data across collection and deployment; 88.75% average success over eight real-robot tasks, generalizing to unseen poses and transferring across three embodiments.

**Why it matters**: It tackles dexterous manipulation at the data source, closing the retargeting gap so tactile and contact information stay consistent from training to deployment.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Dexterous/Tactile — 靈巧手與觸覺感測,接觸密集的精細操作(in-hand manipulation)。
- **對轉職 Robotics Engineer 的價值**：示範資料採集介面與本體一致性設計,是靈巧操作落地時最常被忽略卻最關鍵的工程環節。
- **與本專案關係**：指尖觸覺與零落差資料補足純視覺 VLA 在精細接觸控制上的不足,讓策略在真機上更可靠。
