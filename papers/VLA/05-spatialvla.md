# SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model

> 領域：VLA（視覺語言動作模型）｜ arXiv [2501.15830](https://arxiv.org/abs/2501.15830) ｜ 發表 2025-01-27 ｜ [PDF](https://arxiv.org/pdf/2501.15830)

| 項目 | 內容 |
|------|------|
| 標題 | SpatialVLA: Exploring Spatial Representations for Visual-Language-Action Model |
| 作者 | Delin Qu, Haoming Song, Qizhi Chen, et al. |
| 發表 | 2025-01-27（arXiv 2501.15830） |
| 領域 | VLA（Vision-Language-Action，具身智慧/機器人） |
| 一句話定位 | 2025-01｜引入空間表徵的 VLA |
| 連結 | [Abstract](https://arxiv.org/abs/2501.15830) ・ [PDF](https://arxiv.org/pdf/2501.15830) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：VLA 模型把視覺與語言輸入直接映射成機器人動作。作者主張「空間理解」才是機器人操作的關鍵——機器人要抓取、移動物件，必須理解三維空間中的位置關係。然而多數 VLA 對 3D 空間資訊的利用不足，限制了跨機器人、跨任務的泛化能力。

**方法**：SpatialVLA 提出兩項核心設計。其一是 Ego3D 位置編碼（Ego3D Position Encoding），把 3D 資訊注入 VLA 的輸入觀測中；其二是自適應動作網格（Adaptive Action Grids），用可自適應離散化的動作網格來表示機器人的空間移動動作，藉此學到可泛化、可遷移的空間動作知識。模型在 110 萬筆真實世界機器人 episode 上預訓練，再以零樣本方式直接應用於各種任務。

**關鍵貢獻**：
- 提出 Ego3D 位置編碼，將 3D 空間資訊注入 VLA 的輸入觀測。
- 提出自適應動作網格，以可調離散化網格表示空間動作，促進跨機器人控制的可遷移性。
- 在 110 萬筆真實世界機器人 episode 上預訓練出通用操作策略，並能零樣本執行多任務。
- 微調時可將預學的動作網格「重新離散化」以對應新機器人/新場景，展現分布內泛化與分布外適應能力。

**為什麼重要**：SpatialVLA 點出空間表徵是 VLA 泛化的關鍵瓶頸，並用 3D 位置編碼與自適應動作網格給出可行解法，為「跨本體、跨場景的通用機器人策略」提供了新的空間感知建模思路（程式碼將開源）。

## 🇬🇧 English Summary

**Problem**: VLA models map vision and language inputs directly into robot actions. The authors argue spatial understanding is the keypoint of robot manipulation—robots must grasp and move objects by reasoning about 3D spatial relations—yet most VLAs underuse 3D spatial information, limiting cross-robot, cross-task generalization.

**Approach**: SpatialVLA introduces Ego3D Position Encoding to inject 3D information into the VLA's input observations, and Adaptive Action Grids that represent spatial robot movements via adaptively discretized grids, enabling generalizable, transferable spatial action knowledge. It is pre-trained on 1.1M real-world robot episodes and applied zero-shot to many tasks.

**Key contributions**:
- Ego3D Position Encoding injecting 3D spatial information into VLA input observations.
- Adaptive Action Grids representing spatial actions via tunable discretized grids for transferable cross-robot control.
- A generalist policy pre-trained on 1.1M real-world episodes, capable of zero-shot multi-task execution.
- Fine-tuning by re-discretizing pre-learned action grids for new robots/setups, showing in-distribution generalization and out-of-distribution adaptation.

**Why it matters**: SpatialVLA identifies spatial representation as a key bottleneck for VLA generalization and offers concrete solutions via 3D position encoding and adaptive action grids, advancing spatially-aware modeling for cross-embodiment, cross-setup generalist robot policies (code to be open-sourced).

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLA 論文，但 VLA 是當前具身智慧/機器人最前沿方向，與 agent、多模態趨勢相連。SpatialVLA 強調「空間理解」，把多模態輸入從 2D 影像+文字擴展到顯式 3D 空間建模，呼應了多模態模型從平面感知走向立體世界理解的趨勢。
- **同領域**：相較於 OpenVLA → π0 → π0.5 著重資料規模與生成式動作、GR00T N1 著重人形雙系統，SpatialVLA 切入點是「空間表徵」這一獨特維度；三條路線（開源奠基、生成式動作、空間感知）共同構成 2024-2025 VLA 的研究全貌。
