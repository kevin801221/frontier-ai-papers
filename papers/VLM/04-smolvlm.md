# SmolVLM: Redefining small and efficient multimodal models

> 領域：VLM（視覺語言模型）｜ arXiv [2504.05299](https://arxiv.org/abs/2504.05299) ｜ 發表 2025-04-07 ｜ [PDF](https://arxiv.org/pdf/2504.05299)

| 項目 | 內容 |
|------|------|
| 標題 | SmolVLM: Redefining small and efficient multimodal models |
| 作者 | Andrés Marafioti, Orr Zohar, Miquel Farré, et al. |
| 發表 | 2025-04-07（arXiv 2504.05299） |
| 領域 | VLM（視覺語言模型 Vision-Language Model） |
| 一句話定位 | 2025-04｜小型高效多模態，端側可跑 |
| 連結 | [Abstract](https://arxiv.org/abs/2504.05299) ・ [PDF](https://arxiv.org/pdf/2504.05299) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：大型 VLM 雖然表現優異，卻需要龐大運算資源，難以部署到手機與邊緣裝置。而小型 VLM 往往沿用大模型的設計（如大量 image token），導致 GPU 記憶體浪費、實用性受限。如何專為「資源受限推論」重新設計小模型？

**方法**：SmolVLM 是一系列專為高效推論打造的緊湊多模態模型。作者系統性地探索架構配置、tokenization 策略與資料整理，找出能在最小記憶體佔用下大幅提升影像與影片任務表現的關鍵設計選擇，特別採用積極且高效的圖像 token 化以節省記憶體。

**關鍵貢獻**：
- 系統性研究架構、tokenization 與資料整理對小型 VLM 效率的影響。
- 最小型 SmolVLM-256M 推論時佔用低於 1GB GPU 記憶體，卻勝過大它 300 倍的 Idefics-80B。
- 最大型 2.2B 模型可媲美佔用兩倍 GPU 記憶體的 SOTA VLM。
- 不僅處理靜態影像，亦展現穩健的影片理解能力。

**為什麼重要**：它證明透過策略性架構優化與高效 token 化，可在極小規模下達成強多模態表現，讓 VLM 真正落地於手機與邊緣裝置，實現節能、實用的端側部署。

## 🇬🇧 English Summary

**Problem**: Large VLMs perform well but demand heavy compute, blocking mobile and edge deployment. Small VLMs usually copy large-model design choices (e.g., extensive image tokenization), wasting GPU memory. How to design small models specifically for resource-efficient inference?

**Approach**: SmolVLM is a series of compact multimodal models engineered for efficient inference. The authors systematically explore architecture, tokenization strategies, and data curation, identifying choices that yield large gains on image and video tasks with minimal memory footprint, using aggressive yet efficient tokenization.

**Key contributions**:
- Systematic study of architecture, tokenization, and data curation for small-VLM efficiency.
- SmolVLM-256M uses under 1GB GPU memory yet outperforms the 300x larger Idefics-80B.
- The largest 2.2B model rivals SOTA VLMs that consume twice the GPU memory.
- Robust video comprehension beyond static images.

**Why it matters**: It shows strategic architectural and tokenization choices enable strong multimodal performance at tiny scales, making practical, energy-efficient on-device VLM deployment feasible.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關。SmolVLM 的端側高效路線與「04 LlamaIndex 多模態文件」在資源受限下處理多模態內容的需求相通；其效率取向亦可對照「08 UniRL 多模態」對實用部署的關注。
- **同領域**：與本批 Kimi-VL 同樣強調效率，但 SmolVLM 走「極小密集模型」路線（256M～2.2B），Kimi-VL 走 MoE；皆指向 VLM 的落地與成本控制。
