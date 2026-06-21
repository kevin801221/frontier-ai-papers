# Depth Pro: Sharp Monocular Metric Depth in Less Than a Second

> 領域：CV（電腦視覺）｜ arXiv [2410.02073](https://arxiv.org/abs/2410.02073) ｜ 發表 2024-10-02 ｜ [PDF](https://arxiv.org/pdf/2410.02073)

| 項目 | 內容 |
|------|------|
| 標題 | Depth Pro: Sharp Monocular Metric Depth in Less Than a Second |
| 作者 | Aleksei Bochkovskii, Amaël Delaunoy, Hugo Germain, et al. |
| 發表 | 2024-10-02（arXiv 2410.02073） |
| 領域 | CV（Computer Vision，電腦視覺） |
| 一句話定位 | 2024-10｜秒級單目 metric 深度 |
| 連結 | [Abstract](https://arxiv.org/abs/2410.02073) ・ [PDF](https://arxiv.org/pdf/2410.02073) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：單目深度估計長期面臨三難：要有「絕對尺度（metric）」、要有「銳利的高頻細節與精準邊界」，同時還要「快速」。過往方法往往得依賴相機內參等中繼資料才能還原尺度，限制了零樣本（zero-shot）部署的實用性。

**方法**：Depth Pro 是一個零樣本 metric 單目深度估計的基礎模型。它合成出高解析度、邊界極為銳利且富含高頻細節的深度圖，且預測值具有絕對尺度，不需依賴相機內參等中繼資料。技術上採用高效的多尺度視覺 Transformer 進行稠密預測，並以結合真實與合成資料的訓練協定，兼顧 metric 精度與細緻邊界描繪。

**關鍵貢獻**：
- 提出零樣本 metric 單目深度基礎模型，輸出具絕對尺度且不需相機內參等中繼資料。
- 採用高效多尺度視覺 Transformer，0.3 秒內產出 2.25 百萬畫素深度圖（標準 GPU）。
- 結合真實與合成資料的訓練協定，同時達成高 metric 精度與細緻邊界。
- 提出針對深度圖邊界精度的專用評估指標，並能從單張影像做 SOTA 焦距估計。

**為什麼重要**：Depth Pro 同時滿足 metric、銳利與快速三項需求，且零樣本可用、不需相機參數，大幅降低單目深度在實際場景的部署門檻，程式碼與權重皆公開。

## 🇬🇧 English Summary

**Problem**: Monocular depth has long faced a trilemma: it must be metric (absolute scale), sharp with fine boundaries, and fast. Prior methods often needed metadata like camera intrinsics to recover scale, limiting zero-shot deployment.

**Approach**: Depth Pro is a foundation model for zero-shot metric monocular depth. It synthesizes high-resolution depth maps with exceptional sharpness and high-frequency detail; predictions are metric with absolute scale and require no metadata such as intrinsics. It uses an efficient multi-scale vision transformer for dense prediction and a training protocol combining real and synthetic data to achieve both metric accuracy and fine boundary tracing.

**Key contributions**:
- A zero-shot metric monocular depth foundation model with absolute scale, no intrinsics needed.
- An efficient multi-scale vision transformer producing a 2.25-megapixel depth map in 0.3 seconds on a standard GPU.
- A real-plus-synthetic training protocol achieving high metric accuracy with sharp boundaries.
- Dedicated boundary-accuracy metrics and state-of-the-art single-image focal length estimation.

**Why it matters**: Depth Pro delivers metric, sharp, and fast depth at once—zero-shot and without camera parameters—greatly lowering the barrier to real-world monocular depth, with code and weights released.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：02 MediaPipe 即時動作捕捉（即時 3D 姿態可結合單目深度做空間定位）、06 UniCorrn 對應匹配（CVPR 2026，深度與對應同為幾何感知基石）、12 RF-DETR 即時偵測（同屬秒級／即時推論的視覺模型，偵測 + 深度可組成感知 pipeline）。
- **同領域**：與 02 VGGT 互補——Depth Pro 走單目 metric 深度、VGGT 走多視角統一 3D 重建。
