# VGGT: Visual Geometry Grounded Transformer

> 領域：CV（電腦視覺）｜ arXiv [2503.11651](https://arxiv.org/abs/2503.11651) ｜ 發表 2025-03-14 ｜ [PDF](https://arxiv.org/pdf/2503.11651)

| 項目 | 內容 |
|------|------|
| 標題 | VGGT: Visual Geometry Grounded Transformer |
| 作者 | Jianyuan Wang, Minghao Chen, Nikita Karaev, et al. |
| 發表 | 2025-03-14（arXiv 2503.11651） |
| 領域 | CV（Computer Vision，電腦視覺） |
| 一句話定位 | 2025-03｜CVPR 2025 best paper，前饋 3D 重建 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.11651) ・ [PDF](https://arxiv.org/pdf/2503.11651) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：傳統 3D 電腦視覺多受限於單一任務的專用模型，且常需透過視覺幾何最佳化的後處理才能得到結果，流程繁瑣且耗時。如何用單一前饋網路直接、快速地推斷場景的各種 3D 屬性，是一大挑戰。

**方法**：VGGT 是一個前饋式神經網路，能直接從一張、數張到數百張視角的影像中，推斷場景的所有關鍵 3D 屬性，包括相機參數、point maps、深度圖與 3D 點軌跡。它把過去分散的多個 3D 任務統一在單一模型內，且設計簡潔高效，重建影像所需時間不到一秒。

**關鍵貢獻**：
- 提出單一前饋網路，直接從任意數量視角推斷相機參數、point maps、深度圖與 3D 點軌跡。
- 不需視覺幾何最佳化的後處理即可運作，重建時間低於一秒，且表現仍優於需後處理的方法。
- 在相機參數估計、多視角深度估計、稠密點雲重建與 3D 點追蹤等多項 3D 任務上達到 state-of-the-art。
- 將預訓練的 VGGT 作為特徵骨幹可顯著提升下游任務（如非剛性點追蹤、前饋式新視角合成）。

**為什麼重要**：VGGT 以單一前饋模型整合多項 3D 任務並達到秒級速度，是 3D 視覺從「任務專用 + 最佳化後處理」邁向「通用前饋基礎模型」的重要一步，程式碼與模型皆公開。

## 🇬🇧 English Summary

**Problem**: 3D computer vision models have typically been specialized for single tasks and often require post-processing with visual geometry optimization, making pipelines slow and fragmented. Directly and quickly inferring a scene's many 3D attributes with one feed-forward network is hard.

**Approach**: VGGT is a feed-forward network that directly infers all key 3D attributes of a scene—camera parameters, point maps, depth maps, and 3D point tracks—from one, a few, or hundreds of views. It unifies previously separate 3D tasks in a single, simple, efficient model that reconstructs images in under one second.

**Key contributions**:
- A single feed-forward network inferring camera parameters, point maps, depth maps, and 3D point tracks from any number of views.
- Operates without geometry-optimization post-processing, reconstructing in under a second while still beating methods that need it.
- State-of-the-art on camera estimation, multi-view depth, dense point-cloud reconstruction, and 3D point tracking.
- Pretrained VGGT as a feature backbone significantly boosts downstream tasks like non-rigid tracking and novel view synthesis.

**Why it matters**: VGGT moves 3D vision from task-specific, optimization-heavy pipelines toward a general feed-forward foundation model at real-time speed, with code and models public.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：02 MediaPipe 即時動作捕捉（同為即時空間/姿態感知，可與 VGGT 的 3D 重建互補）、06 UniCorrn 對應匹配（CVPR 2026，跨視角對應正是 VGGT 點追蹤的核心能力）、12 RF-DETR 即時偵測（同屬追求即時推論的視覺模型）。
- **同領域**：可與 04 Depth Pro 比較——兩者都產出深度，但 VGGT 走多視角統一 3D 路線、Depth Pro 走單目 metric 深度。
