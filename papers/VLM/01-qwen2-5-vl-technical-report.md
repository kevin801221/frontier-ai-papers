# Qwen2.5-VL Technical Report

> 領域：VLM（視覺語言模型）｜ arXiv [2502.13923](https://arxiv.org/abs/2502.13923) ｜ 發表 2025-02-19 ｜ [PDF](https://arxiv.org/pdf/2502.13923)

| 項目 | 內容 |
|------|------|
| 標題 | Qwen2.5-VL Technical Report |
| 作者 | Shuai Bai, Keqin Chen, Xuejing Liu, et al. |
| 發表 | 2025-02-19（arXiv 2502.13923） |
| 領域 | VLM（視覺語言模型 Vision-Language Model） |
| 一句話定位 | 2025-02｜阿里視覺語言旗艦，文件/影片/grounding |
| 連結 | [Abstract](https://arxiv.org/abs/2502.13923) ・ [PDF](https://arxiv.org/pdf/2502.13923) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：如何讓視覺語言模型不只能「看懂」靜態圖片，還能精準定位物件、解析複雜文件，並理解長達數小時的影片，進而成為可在真實世界執行任務的視覺代理人。

**方法**：Qwen2.5-VL 從頭訓練一個原生動態解析度的 Vision Transformer（ViT），搭配 Window Attention 在維持原生解析度的同時降低運算負擔；並引入動態解析度處理與絕對時間編碼，使模型能原生感知空間尺度與時間動態，處理不同尺寸影像與超長影片（達數小時）並做到秒級事件定位。

**關鍵貢獻**：
- 精準物件定位：可用 bounding box 或座標點準確標定物件位置（grounding）。
- 強大文件解析：能從發票、表單、表格抽取結構化資料，並分析圖表、示意圖與版面。
- 長影片理解：透過絕對時間編碼支援數小時影片與秒級事件定位。
- 提供三種尺寸（從端側 AI 到高效能運算），旗艦 72B 在文件與圖表理解上對標 GPT-4o 與 Claude 3.5 Sonnet。

**為什麼重要**：它把 VLM 從「圖片問答」推進到「可操作電腦與手機的互動視覺代理」，並在文件與圖表理解這類高商業價值場景上達到頂尖水準，同時保留 Qwen2.5 的語言能力。

## 🇬🇧 English Summary

**Problem**: How can a VLM go beyond static image captioning to precisely localize objects, parse complex documents, and comprehend hours-long videos so it can act as a real-world visual agent?

**Approach**: Qwen2.5-VL trains a native dynamic-resolution ViT from scratch with Window Attention to cut compute while preserving native resolution. It adds dynamic-resolution processing and absolute time encoding, letting the model natively perceive spatial scale and temporal dynamics without traditional normalization.

**Key contributions**:
- Accurate object localization via bounding boxes or points (grounding).
- Robust structured extraction from invoices, forms, tables, charts, and layouts.
- Long-video understanding up to hours with second-level event localization.
- Three model sizes from edge AI to HPC; the flagship 72B matches GPT-4o and Claude 3.5 Sonnet, especially in document and diagram understanding, while retaining Qwen2.5 language ability.

**Why it matters**: It elevates VLMs into interactive visual agents capable of operating computers and mobile devices, excelling at high-value document and diagram tasks.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關。Qwen2.5-VL 的文件解析能力呼應「04 LlamaIndex 多模態文件」的文件智慧主題；其視覺代理特性亦與「08 UniRL 多模態」的多模態方向相通。
- **同領域**：與本批的 InternVL3、Kimi-VL 同屬 2025 開源視覺語言旗艦，皆強調文件/影片/長上下文能力。
