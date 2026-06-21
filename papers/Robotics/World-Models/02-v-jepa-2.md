# V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning

> 領域：Robotics ▸ World Models（世界模型）｜ arXiv [2506.09985](https://arxiv.org/abs/2506.09985) ｜ 發表 2025-06-11 ｜ [PDF](https://arxiv.org/pdf/2506.09985)

| 項目 | 內容 |
|------|------|
| 標題 | V-JEPA 2: Self-Supervised Video Models Enable Understanding, Prediction and Planning |
| 作者 | Mido Assran, Adrien Bardes, David Fan, et al. |
| 發表 | 2025-06-11（arXiv 2506.09985） |
| 子領域 | Robotics ▸ World Models（世界模型，讓機器人預測與規劃） |
| 一句話定位 | 2025-06｜Meta 自監督影片世界模型,理解/預測/規劃(V-JEPA 2) |
| 連結 | [Abstract](https://arxiv.org/abs/2506.09985) ・ [PDF](https://arxiv.org/pdf/2506.09985) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：現代 AI 的一大挑戰是主要透過「觀察」就學會理解世界並學會行動。如何用大量無標註的網路影片（加上少量機器人互動資料），訓練出能同時理解、預測並在物理世界中規劃的模型？

**方法**：先以「無動作（action-free）」的聯合嵌入預測架構（JEPA）在超過 100 萬小時的網路影片與影像上自監督預訓練，得到 V-JEPA 2。接著用 Droid 資料集中少於 62 小時的無標註機器人影片，後訓練出「潛在動作條件（latent action-conditioned）」的世界模型 V-JEPA 2-AC，使其能依影像目標進行規劃。

**關鍵貢獻**：
- 動作理解達 Something-Something v2 77.3 top-1，人類動作預期在 Epic-Kitchens-100 達 39.7 recall-at-5，超越任務專屬模型。
- 對齊大型語言模型後，在 8B 規模多項影片問答達 SOTA（PerceptionTest 84.0、TempCompass 76.9）。
- V-JEPA 2-AC 僅用 <62 小時無標註機器人影片後訓練。
- 在兩個不同實驗室的 Franka 機械臂上 zero-shot 部署，靠影像目標規劃完成抓取與放置，無需現場資料、任務專屬訓練或獎勵。

**為什麼重要**：證明「網路規模自監督 + 少量機器人互動」即可得到能在真實世界規劃的世界模型，大幅降低對昂貴機器人標註資料的依賴。

## 🇬🇧 English Summary

**Problem**: A key AI challenge is learning to understand and act in the world largely by observation. Can web-scale unlabeled video, plus a little robot interaction data, yield a model that understands, predicts, and plans in the physical world?

**Approach**: An action-free joint-embedding-predictive architecture (V-JEPA 2) is self-supervised pre-trained on over 1 million hours of internet video and images. It is then post-trained into a latent action-conditioned world model, V-JEPA 2-AC, using under 62 hours of unlabeled robot videos from Droid for image-goal planning.

**Key contributions**:
- Strong motion understanding (77.3 on Something-Something v2) and SOTA action anticipation (39.7 recall-at-5 on Epic-Kitchens-100).
- Aligned with an LLM, reaches SOTA video QA at 8B scale (84.0 PerceptionTest, 76.9 TempCompass).
- V-JEPA 2-AC deploys zero-shot on Franka arms in two labs, doing pick-and-place via image-goal planning with no in-environment data, task-specific training, or reward.

**Why it matters**: It shows web-scale self-supervision plus minimal robot interaction can produce a world model that plans in reality, cutting reliance on costly robot labels.

---

## 🔗 關聯 (Related)

- **機器人子領域**：World Models — 學習環境動態，讓機器人想像/預測/規劃(Cosmos、V-JEPA 2 為代表)。
- **對轉職 Robotics Engineer 的價值**：V-JEPA 2 展示 JEPA 潛在空間預測 + 影像目標規劃的完整路線，是理解「自監督世界模型如何驅動真實機械臂」的必讀範例。
- **與本專案關係**：V-JEPA 2-AC 的「潛在動作條件世界模型」正是 world 與 action 結合的代表，可作為 VLA／操作策略融合成 world-action model 的設計藍本。其中一篇是 survey，請當綜述總結。
