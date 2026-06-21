# Dream-Tac: A Unified Tactile World Action Model for Contact-Rich Robot Manipulation

> 領域：Robotics ▸ Dexterous/Tactile（靈巧手與觸覺）｜ arXiv [2606.08737](https://arxiv.org/abs/2606.08737) ｜ 發表 2026-06-07 ｜ [PDF](https://arxiv.org/pdf/2606.08737)

| 項目 | 內容 |
|------|------|
| 標題 | Dream-Tac: A Unified Tactile World Action Model for Contact-Rich Robot Manipulation |
| 作者 | Yunfan Lou, Yifan Ye, Yankai Fu, et al. |
| 發表 | 2026-06-07（arXiv 2606.08737） |
| 子領域 | Robotics ▸ Dexterous/Tactile（靈巧手操作與觸覺感測） |
| 一句話定位 | 2026-06｜統一觸覺 world action model,接觸密集操作(Dream-Tac) |
| 連結 | [Abstract](https://arxiv.org/abs/2606.08737) ・ [PDF](https://arxiv.org/pdf/2606.08737) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：World action model（世界動作模型）繼承了世界模型的預測能力,讓動作生成能由「預期的未來觀測」引導。但既有方法主要依賴視覺,在接觸密集（contact-rich）操作中往往失效,因為關鍵線索其實來自物理接觸本身。

**方法**：本文提出 Dream-Tac,一個統一的「觸覺世界動作模型」,同時建模動作、未來視覺觀測與觸覺動態。它導入兩項設計:(i) contact-gated visuotactile fusion（接觸閘控的視觸覺融合),選擇性地整合觸覺訊號;(ii) contact-aware attention bias（接觸感知的注意力偏置),更好地調節操作過程中的跨模態互動。為支援即時部署,作者再設計雙層加速策略:訓練時重構接觸感知偏置以保留融合注意力路徑,推論時引入 cache-based diffusion 加速。

**關鍵貢獻**：
- 提出統一視觸覺世界動作模型 Dream-Tac,聯合建模動作、未來視覺與觸覺動態。
- 接觸閘控融合 + 接觸感知注意力偏置,精準調控跨模態互動。
- 雙層加速:訓練最高快 2.9 倍、推論最高快 1.8 倍。
- 在六項接觸密集任務上,動作準確度平均提升 31.7%;程式碼開源。

**為什麼重要**：它示範了把觸覺納入世界模型預測迴路,可直接補上純視覺方法在接觸密集場景的盲點,並兼顧即時性,對實機部署有實質價值。

## 🇬🇧 English Summary

**Problem**: World action models inherit the predictive power of world models so action generation can be guided by anticipated future observations. Yet they rely mainly on vision and often fail in contact-rich manipulation, where the decisive cues come from physical interaction itself.

**Approach**: Dream-Tac is a unified Tactile-World Action Model that jointly models actions, future visual observations, and tactile dynamics. It introduces contact-gated visuotactile fusion to selectively integrate tactile signals, and a contact-aware attention bias to regulate cross-modal interactions during manipulation. A dual-level acceleration strategy reformulates the contact-aware bias to preserve the fused attention path in training and adds cache-based diffusion acceleration at inference.

**Key contributions**:
- A unified visuotactile world action model jointly predicting action, future vision, and tactile dynamics.
- Contact-gated fusion plus contact-aware attention bias for controllable cross-modal integration.
- Up to 2.9x faster training and 1.8x faster inference; 31.7% average action-accuracy gain over six contact-rich tasks; code released.

**Why it matters**: It shows that folding touch into the world-model prediction loop directly fixes the blind spots of vision-only methods in contact-rich settings while staying real-time deployable.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Dexterous/Tactile — 靈巧手與觸覺感測,接觸密集的精細操作(in-hand manipulation)。
- **對轉職 Robotics Engineer 的價值**：理解如何把觸覺訊號與世界模型預測整合,並在實機上做到即時加速,是接觸密集操作工程化的關鍵能力。
- **與本專案關係**：觸覺世界建模補足了純視覺 VLA 看不見接觸力的缺口,讓策略在貼合、插裝等場景更穩。
