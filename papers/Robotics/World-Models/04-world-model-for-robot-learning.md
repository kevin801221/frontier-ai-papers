# World Model for Robot Learning: A Comprehensive Survey

> 領域：Robotics ▸ World Models（世界模型）｜ arXiv [2605.00080](https://arxiv.org/abs/2605.00080) ｜ 發表 2026-04-30 ｜ [PDF](https://arxiv.org/pdf/2605.00080)

| 項目 | 內容 |
|------|------|
| 標題 | World Model for Robot Learning: A Comprehensive Survey |
| 作者 | Bohan Hou, Gen Li, Jindou Jia, et al. |
| 發表 | 2026-04-30（arXiv 2605.00080） |
| 子領域 | Robotics ▸ World Models（世界模型，讓機器人預測與規劃） |
| 一句話定位 | 2026-04｜機器人世界模型完整綜述 |
| 連結 | [Abstract](https://arxiv.org/abs/2605.00080) ・ [PDF](https://arxiv.org/pdf/2605.00080) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：世界模型（即「環境如何隨動作演化」的預測性表徵）已成為機器人學習的核心組件，支撐策略學習、規劃、模擬、評測與資料生成，並隨基礎模型與大規模影片生成快速演進。但相關文獻在架構、功能角色與具身應用領域上仍相當零散，缺乏一個從機器人學習視角出發的系統整理。

**方法（綜述範圍）**：本文以機器人學習觀點全面回顧世界模型。檢視世界模型如何與機器人策略耦合、如何作為強化學習與評測的「學習式模擬器」，以及機器人影片世界模型如何從「基於想像的生成」演進到可控、結構化、基礎規模（foundation-scale）的形式；並延伸連結到導航與自動駕駛，整理代表性資料集、基準與評測協定。

**關鍵貢獻**：
- 系統性梳理快速成長的機器人世界模型文獻，釐清關鍵範式與應用。
- 整理世界模型與策略耦合、作為 RL／評測模擬器，以及影片世界模型的演進脈絡。
- 連結導航與自動駕駛場景，並彙整代表性資料集、基準與評測協定。
- 指出具身智能中預測性建模的主要挑戰與未來方向，並維護持續更新的 GitHub 資源庫。

**為什麼重要**：作為一份綜述，它把分散的世界模型研究整合成清晰地圖，是快速建立全領域認知、定位本子領域其他論文（如 Cosmos、V-JEPA 2、Kairos）的入門與索引。

## 🇬🇧 English Summary

**Problem**: World models—predictive representations of how environments evolve under actions—have become central to robot learning, supporting policy learning, planning, simulation, evaluation, and data generation. Yet the literature is fragmented across architectures, functional roles, and embodied application domains.

**Approach (survey scope)**: This survey comprehensively reviews world models from a robot-learning perspective. It examines how world models couple with robot policies, serve as learned simulators for reinforcement learning and evaluation, and how robotic video world models have progressed from imagination-based generation to controllable, structured, foundation-scale formulations, extending to navigation and autonomous driving.

**Key contributions**:
- Systematically reviews the fast-growing world-model literature for robot learning, clarifying paradigms and applications.
- Organizes policy coupling, learned simulators for RL/evaluation, and the evolution of video world models.
- Connects to navigation and driving and summarizes representative datasets, benchmarks, and evaluation protocols.
- Highlights challenges and future directions, with a regularly updated GitHub repository.

**Why it matters**: As a survey, it consolidates scattered research into a clear map—an ideal entry point and index for the rest of this subfield (e.g., Cosmos, V-JEPA 2, Kairos).

---

## 🔗 關聯 (Related)

- **機器人子領域**：World Models — 學習環境動態，讓機器人想像/預測/規劃(Cosmos、V-JEPA 2 為代表)。
- **對轉職 Robotics Engineer 的價值**：這篇綜述提供完整的範式分類、資料集與基準索引，是建立世界模型全局觀、規劃學習路徑的最佳起點。
- **與本專案關係**：本篇即為 survey，系統整理世界模型如何與機器人策略耦合，正是理解 world 與 action 結合成 world-action model 的綜述地圖。其中一篇是 survey，請當綜述總結。
