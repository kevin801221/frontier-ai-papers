# World Action Models are Zero-shot Policies

> 領域：Robotics ▸ VLA（視覺語言動作）｜ arXiv [2602.15922](https://arxiv.org/abs/2602.15922) ｜ 發表 2026-02-17 ｜ [PDF](https://arxiv.org/pdf/2602.15922)

| 項目 | 內容 |
|------|------|
| 標題 | World Action Models are Zero-shot Policies |
| 作者 | Seonghyeon Ye, Yunhao Ge, Kaiyuan Zheng, et al. |
| 發表 | 2026-02-17（arXiv 2602.15922） |
| 子領域 | Robotics ▸ VLA（視覺語言動作模型） |
| 一句話定位 | 2026-02｜world action model 當零樣本策略，補 VLA 物理泛化弱點 |
| 連結 | [Abstract](https://arxiv.org/abs/2602.15922) ・ [PDF](https://arxiv.org/pdf/2602.15922) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：當前最先進的 VLA 模型擅長語意泛化，卻難以在新環境中泛化到「未見過的物理動作」。

**方法**：提出 DreamZero，一個建立在預訓練影片擴散骨幹上的「世界動作模型」（World Action Model, WAM）。與 VLA 不同，WAM 透過預測未來的世界狀態與動作來學習物理動態，把影片當成「世界如何演變」的稠密表徵。藉由聯合建模影片與動作，DreamZero 能從異質的機器人資料中有效學會多樣技能，而不需依賴重複示範。

**關鍵貢獻**：
- 提出 WAM 範式與 DreamZero：以影片擴散骨幹聯合建模影片與動作，學習物理動態。
- 在真實機器人實驗中，對新任務與新環境的泛化能力相較最先進 VLA 提升超過 2 倍。
- 透過模型與系統優化，讓 14B 自回歸影片擴散模型能以 7Hz 進行即時閉迴路控制。
- 展示兩種跨本體遷移：僅 10–20 分鐘的他機器人／人類純影片示範即帶來逾 42% 相對提升；僅 30 分鐘 play 資料即可少樣本適配新本體，同時保留零樣本泛化。

**為什麼重要**：它直指 VLA 在物理泛化上的弱點，提出以世界模型學動態的替代路線，並證明大型影片擴散模型可達成即時控制與高效跨本體遷移。

## 🇬🇧 English Summary

**Problem**: State-of-the-art VLA models excel at semantic generalization but struggle to generalize to unseen physical motions in novel environments.

**Approach**: The authors introduce DreamZero, a World Action Model (WAM) built on a pretrained video diffusion backbone. Unlike VLAs, WAMs learn physical dynamics by predicting future world states and actions, using video as a dense representation of how the world evolves. By jointly modeling video and action, DreamZero learns diverse skills from heterogeneous robot data without relying on repetitive demonstrations.

**Key contributions**:
- Proposes the WAM paradigm and DreamZero, jointly modeling video and action over a video-diffusion backbone to learn physical dynamics.
- Achieves over 2x improvement in generalization to new tasks and environments versus state-of-the-art VLAs in real robot experiments.
- Through model and system optimization, enables a 14B autoregressive video diffusion model to run real-time closed-loop control at 7Hz.
- Demonstrates cross-embodiment transfer: video-only demos from other robots or humans yield over 42% relative improvement with 10-20 minutes of data, and few-shot adaptation to a new embodiment with only 30 minutes of play data while retaining zero-shot generalization.

**Why it matters**: It targets the physical-generalization weakness of VLAs with a world-model alternative, and shows large video-diffusion models can deliver real-time control and efficient cross-embodiment transfer.

---

## 🔗 關聯 (Related)

- **機器人子領域**：VLA — 把視覺+語言輸入直接映射成機器人動作。
- **對轉職 Robotics Engineer 的價值**：理解 VLA 與世界模型路線的取捨，以及如何用影片擴散學物理動態、達成即時閉迴路與跨本體遷移。
- **與本專案關係**：與現有 `papers/VLA/`（OpenVLA/π0/π0.5/GR00T 等 7 篇）互補，串起具身智慧脈絡。
