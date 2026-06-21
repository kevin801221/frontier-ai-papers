# RF-DETR: Neural Architecture Search for Real-Time Detection Transformers

> 領域：CV（電腦視覺）｜ arXiv [2511.09554](https://arxiv.org/abs/2511.09554) ｜ 發表 2025-11-12 ｜ [PDF](https://arxiv.org/pdf/2511.09554)

| 項目 | 內容 |
|------|------|
| 標題 | RF-DETR: Neural Architecture Search for Real-Time Detection Transformers |
| 作者 | Isaac Robinson, Peter Robicheaux, Matvei Popov, et al. |
| 發表 | 2025-11-12（arXiv 2511.09554） |
| 領域 | CV（Computer Vision，電腦視覺） |
| 一句話定位 | 2025-11｜NAS 即時偵測 Transformer(對應文章12) |
| 連結 | [Abstract](https://arxiv.org/abs/2511.09554) ・ [PDF](https://arxiv.org/pdf/2511.09554) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：開放詞彙偵測器在 COCO 上表現亮眼，但碰到真實世界、含分布外（out-of-distribution）類別的資料集時常無法泛化。直接把笨重的視覺語言模型（VLM）微調到新領域，成本高且推論慢，難以兼顧精度與即時性。

**方法**：RF-DETR 是一個輕量的「專家型」偵測 Transformer。它用「權重共享的神經架構搜尋（NAS）」為任意目標資料集找出精度—延遲的 Pareto 曲線：先把預訓練 base 網路在目標資料集上微調，再無需重新訓練即可評估數千種不同精度—延遲取捨的網路配置。作者並重新檢視 NAS 的「可調旋鈕」，以提升 DETR 對多樣目標領域的可遷移性。

**關鍵貢獻**：
- 提出權重共享 NAS，微調後不需重訓即可評估數千種配置，產出任意資料集的精度—延遲 Pareto 曲線。
- 重新審視 NAS 可調旋鈕，提升 DETR 對多樣目標領域的遷移能力。
- RF-DETR (nano) 在 COCO 達 48.0 AP，相近延遲下勝 D-FINE (nano) 5.3 AP。
- RF-DETR (2x-large) 在 Roboflow100-VL 上勝 GroundingDINO (tiny) 1.2 AP 且快 20 倍；並為已知首個在 COCO 突破 60 AP 的即時偵測器。

**為什麼重要**：RF-DETR 用 NAS 在單一框架內自動權衡精度與延遲，於 COCO 與 Roboflow100-VL 大幅刷新即時偵測 SOTA，為實務部署提供可直接套用、可調適的即時偵測方案，程式碼已開源。

## 🇬🇧 English Summary

**Problem**: Open-vocabulary detectors shine on COCO but often fail to generalize to real-world datasets with out-of-distribution classes. Fine-tuning a heavy VLM for new domains is costly and slow, making it hard to balance accuracy and real-time speed.

**Approach**: RF-DETR is a lightweight specialist detection transformer. Using weight-sharing neural architecture search (NAS), it discovers accuracy–latency Pareto curves for any target dataset: it fine-tunes a pretrained base network on the target, then evaluates thousands of configurations with different tradeoffs without re-training. The authors also revisit NAS "tunable knobs" to improve DETR transferability across diverse domains.

**Key contributions**:
- Weight-sharing NAS that evaluates thousands of configs without retraining, yielding per-dataset accuracy–latency Pareto curves.
- Revisited tunable knobs improving DETR transferability to diverse target domains.
- RF-DETR (nano) reaches 48.0 AP on COCO, beating D-FINE (nano) by 5.3 AP at similar latency.
- RF-DETR (2x-large) beats GroundingDINO (tiny) by 1.2 AP on Roboflow100-VL while running 20x faster, and is the first real-time detector to surpass 60 AP on COCO.

**Why it matters**: RF-DETR automatically trades accuracy for latency in one NAS framework, setting new real-time detection SOTA on COCO and Roboflow100-VL, offering a deployable, adaptable real-time detector. Code is open-sourced.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：**直接對應本專案文章 12（YOLOvX 貼文）**——RF-DETR 正是 YOLO 系列即時偵測的 Transformer 路線競品，兩者都在「精度 vs 延遲」這條曲線上競爭，可作為文章 12 的延伸對照（Transformer + NAS vs CNN-based YOLO）。另可參考 02 MediaPipe 即時動作捕捉（同屬即時感知）、06 UniCorrn 對應匹配（CVPR 2026，偵測後的跨幀對應）。
- **同領域**：偵測（RF-DETR）+ 分割（01 SAM 2）+ 深度（04 Depth Pro）可串成完整即時視覺感知 pipeline。
