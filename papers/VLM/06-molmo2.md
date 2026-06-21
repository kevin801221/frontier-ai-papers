# Molmo2: Open Weights and Data for Vision-Language Models with Video Understanding and Grounding

> 領域：VLM（視覺語言模型） ｜ arXiv [2601.10611](https://arxiv.org/abs/2601.10611) ｜ 發表 2026-01-15 ｜ [PDF](https://arxiv.org/pdf/2601.10611)

| 項目 | 內容 |
|------|------|
| 標題 | Molmo2: Open Weights and Data for Vision-Language Models with Video Understanding and Grounding |
| 作者 | Christopher Clark, Jieyu Zhang, Zixian Ma, et al. |
| 發表 | 2026-01-15（arXiv 2601.10611） |
| 領域 | VLM（視覺語言模型） |
| 一句話定位 | 2026-01｜Molmo2，加入影片理解與 grounding 的全開放 VLM（CVPR 2026） |
| 連結 | [Abstract](https://arxiv.org/abs/2601.10611) ・ [PDF](https://arxiv.org/pdf/2601.10611) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：目前最強的影片語言模型（VLM）都是封閉的；而開源模型若非依賴閉源 VLM 蒸餾出的合成資料，就是不公開訓練資料與配方，導致開源社群缺乏自我改進的基礎。更關鍵的是，許多下游應用需要的不只是高層次理解，而是「grounding」——在像素層級用指點（pointing）或追蹤（tracking）定位物件，這甚至連閉源模型都做不到。

**方法**：Molmo2 完全不使用閉源 VLM，自行收集 7 個新影片資料集與 2 個多圖資料集，涵蓋詳細影片字幕（預訓練用）、自由形式影片問答（微調用）、複雜查詢的物件追蹤資料集，以及創新的影片指點資料集。訓練配方採用高效 packing 與訊息樹（message-tree）編碼，並透過視覺 token 的雙向注意力與新的 token 權重策略提升效能。

**關鍵貢獻**：
- 完全自製、不依賴閉源 VLM 的 7 個影片 + 2 個多圖訓練資料集，打破開源資料瓶頸。
- 將 point-driven grounding 能力延伸到單圖、多圖與影片情境。
- 高效訓練配方（packing、message-tree 編碼、雙向視覺注意力、token 權重策略）。
- 8B 模型在影片計數（35.5 vs Qwen3-VL 29.6）、影片指點與追蹤上甚至超越部分閉源模型。

**為什麼重要**：它把「資料與權重全開放」與「像素級 grounding」兩件事同時做到，讓社群首次有真正可複現、可再進步的影片 VLM 基礎，對需要精準定位的下游應用尤其關鍵。

## 🇬🇧 English Summary

**Problem**: The strongest video-language models remain proprietary, and open-weight alternatives either distill from closed VLMs via synthetic data or hide their training recipes. Worse, many applications need pixel-level grounding (pointing, tracking), a capability even proprietary models lack.

**Approach**: Molmo2 introduces 7 new video and 2 multi-image datasets collected without any closed VLM, including detailed video captions, free-form video Q&A, complex-query object tracking, and a novel video pointing dataset. It pairs these with an efficient training recipe using packing, message-tree encoding, bi-directional attention on vision tokens, and a token-weight strategy.

**Key contributions**:
- Fully open, closed-VLM-free training data breaking the open-source data barrier.
- Point-driven grounding across single-image, multi-image, and video.
- Efficient training recipe with packing and message-tree encoding.
- An 8B model that beats open-weight peers and surpasses proprietary models on some grounding tasks (38.4 vs 20.0 F1 video pointing; 56.2 vs 41.1 J&F video tracking).

**Why it matters**: It delivers both fully open data/weights and pixel-level grounding, giving the community a reproducible foundation to keep advancing video VLMs.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關（04 LlamaIndex 多模態、08 UniRL）。
- **同領域**：與多模態基礎模型、視覺 grounding 前沿（如 SAM 系列）方向相通。
