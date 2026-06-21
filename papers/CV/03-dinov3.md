# DINOv3

> 領域：CV（電腦視覺）｜ arXiv [2508.10104](https://arxiv.org/abs/2508.10104) ｜ 發表 2025-08-13 ｜ [PDF](https://arxiv.org/pdf/2508.10104)

| 項目 | 內容 |
|------|------|
| 標題 | DINOv3 |
| 作者 | Oriane Siméoni, Huy V. Vo, Maximilian Seitzer, et al. |
| 發表 | 2025-08-13（arXiv 2508.10104） |
| 領域 | CV（Computer Vision，電腦視覺） |
| 一句話定位 | 2025-08｜自監督視覺特徵新標竿 |
| 連結 | [Abstract](https://arxiv.org/abs/2508.10104) ・ [PDF](https://arxiv.org/pdf/2508.10104) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：自監督學習承諾擺脫人工標註、讓模型隨資料與架構無痛擴展，並能跨來源（自然影像到空拍影像）以單一演算法學習視覺表徵。但在長訓練排程下，稠密特徵圖品質退化是已知卻一直未解的問題，限制了自監督模型的實用性。

**方法**：DINOv3 透過三個簡單而有效的策略推進此願景。第一，謹慎進行資料準備、設計與最佳化，同時擴展資料集與模型規模。第二，提出名為「Gram anchoring」的新方法，有效解決長訓練下稠密特徵圖退化的問題。第三，採用事後（post-hoc）策略，進一步提升模型對解析度、模型大小與文字對齊的彈性。

**關鍵貢獻**：
- 同時擴展資料與模型規模，產出通用視覺基礎模型，無需微調即超越多種設定下的專用 SOTA。
- 提出 Gram anchoring，解決長訓練排程下稠密特徵圖退化的長期難題。
- 以事後策略增強對解析度、模型大小與文字對齊的彈性。
- 釋出 DINOv3 視覺模型套件，提供可擴展、適配不同資源限制與部署情境的方案。

**為什麼重要**：DINOv3 產生高品質的稠密特徵，在多項視覺任務上大幅超越過往自監督與弱監督基礎模型，重新確立自監督視覺特徵的標竿，並以模型套件支援廣泛任務與部署需求。

## 🇬🇧 English Summary

**Problem**: Self-supervised learning promises to remove manual annotation and scale across data and architectures, learning visual features from diverse sources with a single algorithm. But a known, unsolved issue—dense feature maps degrading over long training schedules—has limited its practicality.

**Approach**: DINOv3 advances this vision with three simple, effective strategies. First, it scales both dataset and model size through careful data preparation, design, and optimization. Second, it introduces Gram anchoring, a new method that addresses dense-feature degradation during long training. Third, it applies post-hoc strategies that improve flexibility w.r.t. resolution, model size, and text alignment.

**Key contributions**:
- A versatile vision foundation model that, without fine-tuning, outperforms specialized SOTA across a broad range of settings.
- Gram anchoring, solving the long-standing degradation of dense feature maps over long schedules.
- Post-hoc strategies enhancing flexibility in resolution, model size, and text alignment.
- A released DINOv3 suite offering scalable solutions for diverse resource constraints and deployment scenarios.

**Why it matters**: DINOv3 yields high-quality dense features that significantly surpass prior self- and weakly-supervised foundation models, resetting the bar for self-supervised vision features while serving a wide spectrum of tasks and deployments.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：02 MediaPipe 即時動作捕捉（可受惠於更強的視覺特徵骨幹）、06 UniCorrn 對應匹配（CVPR 2026，稠密特徵正是對應匹配的關鍵基礎）、12 RF-DETR 即時偵測（偵測器可採用此類自監督骨幹提升泛化）。
- **同領域**：與 01 SAM 2、02 VGGT 同屬視覺基礎模型，DINOv3 可作為共通骨幹餵入分割與 3D 重建下游。
