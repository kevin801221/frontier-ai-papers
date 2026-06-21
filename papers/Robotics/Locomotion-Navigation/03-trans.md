# TRANS: Terrain-aware Reinforcement Learning for Agile Navigation of Quadruped Robots under Social Interactions

> 領域：Robotics ▸ Locomotion/Navigation（移動與導航）｜ arXiv [2602.12724](https://arxiv.org/abs/2602.12724) ｜ 發表 2026-02-13 ｜ [PDF](https://arxiv.org/pdf/2602.12724)

| 項目 | 內容 |
|------|------|
| 標題 | TRANS: Terrain-aware Reinforcement Learning for Agile Navigation of Quadruped Robots under Social Interactions |
| 作者 | Wei Zhu, Irfan Tito Kurniawan, Ye Zhao, et al. |
| 發表 | 2026-02-13（arXiv 2602.12724） |
| 子領域 | Robotics ▸ Locomotion/Navigation（腿足移動控制與視覺導航） |
| 一句話定位 | 2026-02｜地形感知 RL 的敏捷導航(TRANS) |
| 連結 | [Abstract](https://arxiv.org/abs/2602.12724) ・ [PDF](https://arxiv.org/pdf/2602.12724) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：傳統四足導航常把運動規劃與移動控制分離,忽略全身約束與地形感知;端到端方法雖較整合,卻需要高頻感測,常有雜訊且運算成本高。多數既有方法又假設靜態環境,難以用於有人群的場景。

**方法**：提出 TRANS,一個用於非結構化地形上四足社會性導航的深度強化學習框架,採兩階段訓練、三條 DRL 流程。(1) TRANS-Loco 用非對稱 actor-critic 做四足移動,無需明確的地形或接觸觀測即可穿越崎嶇地形。(2) TRANS-Nav 用對稱 actor-critic 做社會性導航,在差速驅動運動學下,直接把轉換後的 LiDAR 資料映射為自我代理動作。(3) 統一流程 TRANS 整合前兩者,支援在崎嶇且有社會互動環境中的地形感知四足導航。

**關鍵貢獻**：
- 兩階段、三流程的 DRL 框架,結合移動控制與社會性導航。
- TRANS-Loco 以非對稱 AC 穿越不平地形,無需明確地形或接觸觀測。
- TRANS-Nav 以對稱 AC 直接映射 LiDAR 到動作,處理人群互動。
- 對移動與社會性導航基線進行完整評測,並以硬體實驗驗證 sim-to-real 潛力。

**為什麼重要**：把地形感知移動與社會性導航整合到單一 RL 框架,讓四足機器人能在崎嶇且有人的真實環境中敏捷又安全地行動。

## 🇬🇧 English Summary

**Problem**: Conventional quadrupedal navigation separates motion planning from locomotion control, neglecting whole-body constraints and terrain awareness. End-to-end methods are more integrated but require high-frequency sensing that is often noisy and computationally costly, and most existing approaches assume static environments, limiting their use in human-populated settings.

**Approach**: TRANS is a deep RL framework for quadrupedal social navigation over unstructured terrains, using a two-stage training scheme with three DRL pipelines. (1) TRANS-Loco uses an asymmetric actor-critic for locomotion, traversing uneven terrain without explicit terrain or contact observations. (2) TRANS-Nav uses a symmetric actor-critic for social navigation, mapping transformed LiDAR data directly to ego-agent actions under differential-drive kinematics. (3) A unified TRANS pipeline integrates the two for terrain-aware navigation in uneven, socially interactive environments.

**Key contributions**:
- A two-stage, three-pipeline DRL framework combining locomotion control and social navigation.
- TRANS-Loco traverses uneven terrain via an asymmetric actor-critic without explicit terrain or contact observations.
- TRANS-Nav maps LiDAR directly to actions via a symmetric actor-critic to handle social interactions.
- Comprehensive benchmarks against locomotion and social navigation baselines, with hardware experiments confirming sim-to-real potential.

**Why it matters**: It unifies terrain-aware locomotion and social navigation in a single RL framework, letting quadrupeds move agilely and safely in uneven, human-populated real-world environments.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Locomotion/Navigation — 腿足移動控制與視覺導航。Extreme Parkour 與 ViNT 是奠基必讀。
- **對轉職 Robotics Engineer 的價值**：示範多階段 RL 架構如何同時處理地形感知移動與社會性導航,並重視 sim-to-real 落地。
- **與本專案關係**：在有人群的真實環境中安全移動,是讓機器人與操作、人形控制整合後,能實際進入人類空間執行任務的關鍵一環。
