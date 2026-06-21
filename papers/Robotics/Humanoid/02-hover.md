# HOVER: Versatile Neural Whole-Body Controller for Humanoid Robots

> 領域：Robotics ▸ Humanoid（人形機器人）｜ arXiv [2410.21229](https://arxiv.org/abs/2410.21229) ｜ 發表 2024-10-28 ｜ [PDF](https://arxiv.org/pdf/2410.21229)

| 項目 | 內容 |
|------|------|
| 標題 | HOVER: Versatile Neural Whole-Body Controller for Humanoid Robots |
| 作者 | Tairan He, Wenli Xiao, Toru Lin, et al. |
| 發表 | 2024-10-28（arXiv 2410.21229） |
| 子領域 | Robotics ▸ Humanoid（人形機器人全身控制） |
| 一句話定位 | 2024-10｜NVIDIA 多功能神經全身控制器,統一多種人形控制模式 |
| 連結 | [Abstract](https://arxiv.org/abs/2410.21229) ・ [PDF](https://arxiv.org/pdf/2410.21229) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：人形機器人全身控制需因應多種任務,如導航、移動操作(loco-manipulation)與桌面操作,每種任務需要不同的控制模式。例如導航靠根部速度追蹤,桌面操作則重視上半身關節角度追蹤。既有做法通常為特定指令空間各訓一套策略,導致跨模式難以轉移。

**方法**：HOVER 提出關鍵洞見——全身運動學動作模仿(full-body kinematic motion imitation)可作為所有任務的共同抽象,提供通用的運動技能。基於此,HOVER 採用多模式策略蒸餾(policy distillation)框架,把多種控制模式整併為單一統一策略,並能在不同模式間無縫切換,同時保留各模式的優勢。

**關鍵貢獻**：
- 提出以全身運動學模仿作為跨任務的共同抽象。
- 多模式策略蒸餾框架,將多種控制模式整合為單一策略。
- 支援模式間無縫切換並保留各模式特長。
- 免去為每種模式重訓策略,提升效率與彈性。

**為什麼重要**：它把分散的人形控制模式收斂成一個可擴展的統一控制器,為未來人形應用提供更高效、可重用的控制基礎。

## 🇬🇧 English Summary

**Problem**: Humanoid whole-body control must handle diverse tasks—navigation, loco-manipulation, tabletop manipulation—each demanding a different control mode (e.g., root-velocity tracking vs. upper-body joint-angle tracking). Existing methods train separate policies per command space, limiting transferability across modes.

**Approach**: HOVER's key insight is that full-body kinematic motion imitation can serve as a common abstraction for all these tasks, providing general-purpose motor skills. Building on this, HOVER is a multi-mode policy distillation framework that consolidates diverse control modes into a single unified policy, enabling seamless transitions between modes while preserving each mode's distinct advantages.

**Key contributions**:
- Full-body kinematic motion imitation as a shared abstraction across tasks.
- A multi-mode policy distillation framework unifying control modes into one policy.
- Seamless mode switching while retaining per-mode strengths.
- Eliminates per-mode retraining, improving efficiency and flexibility.

**Why it matters**: It collapses fragmented humanoid control modes into one scalable, reusable controller—a robust foundation for future humanoid applications.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Humanoid — 人形機器人全身控制(whole-body control),當前最熱門方向(GR00T / Figure / Unitree)。
- **對轉職 Robotics Engineer 的價值**：理解策略蒸餾與統一多模式控制器,是打造可部署、可重用人形控制系統的關鍵能力。
- **與本專案關係**：HOVER 的統一控制器可作為 VLA / 世界模型下游的低階執行器,並與 sim2real 訓練流程互補。
