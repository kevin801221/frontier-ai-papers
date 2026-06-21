# ViNT: A Foundation Model for Visual Navigation

> 領域：Robotics ▸ Locomotion/Navigation（移動與導航）｜ arXiv [2306.14846](https://arxiv.org/abs/2306.14846) ｜ 發表 2023-06-26 ｜ [PDF](https://arxiv.org/pdf/2306.14846)

| 項目 | 內容 |
|------|------|
| 標題 | ViNT: A Foundation Model for Visual Navigation |
| 作者 | Dhruv Shah, Ajay Sridhar, Nitish Dashora, et al. |
| 發表 | 2023-06-26（arXiv 2306.14846） |
| 子領域 | Robotics ▸ Locomotion/Navigation（腿足移動控制與視覺導航） |
| 一句話定位 | 2023-06｜視覺導航基礎模型,跨機器人泛化(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2306.14846) ・ [PDF](https://arxiv.org/pdf/2306.14846) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：通用預訓練「基礎模型」已讓實務者能用遠小於從頭學習所需的資料,產出可泛化的解決方案。本文要把這份成功帶到「基於視覺的機器人導航」上。

**方法**：提出 Visual Navigation Transformer(ViNT),以一個通用的「到達目標」目標訓練,可搭配任何導航資料集,並採用彈性的 Transformer 架構來學習導航 affordance,進而高效適配各種下游導航任務。ViNT 在多個既有導航資料集上訓練,涵蓋來自多種機器人平台、數百小時的導航資料。

**關鍵貢獻**：
- 以「到達目標」為通用目標的 Transformer 基礎模型,可用任意導航資料集訓練。
- 展現正向遷移:勝過在單一資料集上訓練的專用模型。
- 可結合擴散式子目標提案探索新環境,搭配長程啟發式可解公里級導航。
- 以類 prompt-tuning 技巧把目標編碼器替換為其他任務模態(如 GPS 航點、路由指令),嵌入同一目標 token 空間,適配新任務規格。

**為什麼重要**：把基礎模型範式引入行動機器人,證明跨平台、跨資料集的視覺導航可泛化並正向遷移,是視覺導航的奠基必讀。

## 🇬🇧 English Summary

**Problem**: General-purpose pre-trained "foundation models" let practitioners build generalizable solutions with far smaller datasets than learning from scratch. This paper brings that success to vision-based robotic navigation.

**Approach**: The authors present the Visual Navigation Transformer (ViNT), trained with a general goal-reaching objective usable with any navigation dataset, using a flexible Transformer architecture to learn navigational affordances and adapt efficiently to varied downstream navigation tasks. ViNT is trained on several existing navigation datasets comprising hundreds of hours of robotic navigation from a variety of robot platforms.

**Key contributions**:
- A Transformer foundation model with a general goal-reaching objective trainable on any navigation dataset.
- Positive transfer, outperforming specialist models trained on singular datasets.
- Augmentable with diffusion-based subgoal proposals to explore novel environments and, with long-range heuristics, solve kilometer-scale navigation.
- Adaptation to novel task specifications via a prompt-tuning-inspired technique, replacing the goal encoder with another modality (e.g., GPS waypoints or routing commands) embedded in the same goal-token space.

**Why it matters**: It establishes the foundation-model paradigm for mobile robotics, showing that cross-platform, cross-dataset visual navigation can generalize and transfer positively.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Locomotion/Navigation — 腿足移動控制與視覺導航。Extreme Parkour 與 ViNT 是奠基必讀。
- **對轉職 Robotics Engineer 的價值**：示範如何把基礎模型與 Transformer 架構應用到導航,理解跨資料集預訓練、目標條件化與下游適配的工程實務。
- **與本專案關係**：視覺導航讓機器人「找到並到達目標」,可與腿足移動、操作及人形控制整合成能在真實場景長距離自主行動的完整機器人。
