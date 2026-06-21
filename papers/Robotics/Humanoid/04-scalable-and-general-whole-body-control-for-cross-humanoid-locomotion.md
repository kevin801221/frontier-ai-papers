# Scalable and General Whole-Body Control for Cross-Humanoid Locomotion

> 領域：Robotics ▸ Humanoid（人形機器人）｜ arXiv [2602.05791](https://arxiv.org/abs/2602.05791) ｜ 發表 2026-02-05 ｜ [PDF](https://arxiv.org/pdf/2602.05791)

| 項目 | 內容 |
|------|------|
| 標題 | Scalable and General Whole-Body Control for Cross-Humanoid Locomotion |
| 作者 | Yufei Xue, YunFeng Lin, Wentao Dong, et al. |
| 發表 | 2026-02-05（arXiv 2602.05791） |
| 子領域 | Robotics ▸ Humanoid（人形機器人全身控制） |
| 一句話定位 | 2026-02｜跨本體通用人形全身控制框架(XHugWBC) |
| 連結 | [Abstract](https://arxiv.org/abs/2602.05791) ・ [PDF](https://arxiv.org/pdf/2602.05791) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：基於學習的全身控制器已成為人形機器人的關鍵驅動力,但多數現有方法需要針對特定機器人(robot-specific)分別訓練。本文研究跨本體(cross-embodiment)人形控制,目標是讓單一策略只需一次性訓練,就能穩健泛化到各式各樣的人形機器人設計。

**方法**：論文提出 XHugWBC 這個新的跨本體訓練框架,透過三項設計實現通用人形控制:(1) 物理一致的形態隨機化(physics-consistent morphological randomization);(2) 跨不同人形語意對齊(semantically aligned)的觀測與動作空間;(3) 能建模形態與動力學特性的有效策略架構。XHugWBC 不綁定任何特定機器人,而是在訓練中內化廣泛的形態與動力學分布,從多樣的隨機本體學得運動先驗(motion priors),取得支援零樣本遷移的強結構偏置。

**關鍵貢獻**：
- 提出跨本體通用人形控制框架 XHugWBC,一次訓練即可泛化。
- 物理一致的形態隨機化。
- 跨人形語意對齊的觀測與動作空間。
- 在 12 個模擬人形與 7 台真實機器人上驗證強泛化與穩健性,支援對未見機器人的零樣本遷移。

**為什麼重要**：它把人形控制從「一機一策」推向「一策通用」,大幅降低為新本體重訓的成本,對人形機器人量產與多平台部署具關鍵價值。

## 🇬🇧 English Summary

**Problem**: Learning-based whole-body controllers drive humanoid robots, but most require robot-specific training. This work studies cross-embodiment humanoid control, aiming for a single policy that robustly generalizes across diverse humanoid designs with one-time training.

**Approach**: The paper introduces XHugWBC, a cross-embodiment training framework enabling generalist humanoid control via: (1) physics-consistent morphological randomization, (2) semantically aligned observation and action spaces across diverse humanoids, and (3) policy architectures that model morphological and dynamical properties. Rather than being tied to any robot, XHugWBC internalizes a broad distribution of morphological and dynamical characteristics during training, learning motion priors from diverse randomized embodiments to acquire a structural bias supporting zero-shot transfer.

**Key contributions**:
- XHugWBC, a cross-embodiment generalist humanoid controller from one-time training.
- Physics-consistent morphological randomization.
- Semantically aligned observation and action spaces across humanoids.
- Validated on twelve simulated humanoids and seven real robots, with zero-shot transfer to unseen robots.

**Why it matters**: It moves humanoid control from one-policy-per-robot toward a universal controller, slashing the cost of retraining for new embodiments—key for mass production and multi-platform deployment.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Humanoid — 人形機器人全身控制(whole-body control),當前最熱門方向(GR00T / Figure / Unitree)。
- **對轉職 Robotics Engineer 的價值**：理解跨本體(cross-embodiment)泛化與形態隨機化,是面向多款人形量產時最有價值的工程思維。
- **與本專案關係**：XHugWBC 的通用控制器可作為 VLA 指令的跨平台執行底座,並與世界模型、sim2real 隨機化技術共構泛化能力。
