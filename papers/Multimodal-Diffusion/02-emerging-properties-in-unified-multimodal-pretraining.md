# Emerging Properties in Unified Multimodal Pretraining

> 領域：Multimodal / Diffusion（多模態與擴散生成）｜ arXiv [2505.14683](https://arxiv.org/abs/2505.14683) ｜ 發表 2025-05-20 ｜ [PDF](https://arxiv.org/pdf/2505.14683)

| 項目 | 內容 |
|------|------|
| 標題 | Emerging Properties in Unified Multimodal Pretraining |
| 作者 | Chaorui Deng, Deyao Zhu, Kunchang Li, et al. |
| 發表 | 2025-05-20（arXiv 2505.14683） |
| 領域 | Multimodal / Diffusion（多模態理解生成、擴散模型） |
| 一句話定位 | 2025-05｜BAGEL，統一多模態預訓練湧現能力 |
| 連結 | [Abstract](https://arxiv.org/abs/2505.14683) ・ [PDF](https://arxiv.org/pdf/2505.14683) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：統一多模態理解與生成的強大能力，目前多半只在閉源的尖端系統中展現；開源社群缺少一個原生支援理解與生成、且能展現複雜多模態推理的基礎模型。

**方法**：本文提出 BAGEL，一個開源的基礎模型，原生支援多模態理解與生成。它採用統一的 decoder-only 架構，在數兆（trillions）token 的大規模「交錯（interleaved）」資料上預訓練，資料涵蓋文字、圖像、影片與網頁。作者強調當以如此多元的交錯資料規模化後，模型會「湧現」出複雜多模態推理能力。屬於「統一理解+生成」模型，主幹為 decoder-only 自回歸式設計。

**關鍵貢獻**：
- 提出 BAGEL：原生支援理解與生成的開源 decoder-only 統一基礎模型。
- 在大規模文字／圖像／影片／網頁交錯資料上預訓練，於標準基準上顯著超越開源統一模型（理解與生成兩端）。
- 觀察到湧現能力：自由形式影像編輯、未來幀預測、3D 操作、世界導航等進階多模態推理。
- 公開關鍵發現、預訓練細節、資料製作協議與程式碼／權重。

**為什麼重要**：它把「統一多模態 + 規模化交錯資料」與「湧現推理」連結起來，提供開源界一個可複現的強基座，推動統一多模態研究。

## 🇬🇧 English Summary

**Problem**: Strong unified multimodal understanding and generation has mostly appeared in proprietary frontier systems; the open community lacks a foundational model that natively supports both and shows complex multimodal reasoning.

**Approach**: The paper introduces BAGEL, an open-source, unified decoder-only foundational model pretrained on trillions of tokens of large-scale interleaved text, image, video, and web data. With such diverse interleaved data at scale, BAGEL exhibits emerging multimodal reasoning. It is a unified understanding-plus-generation model on a decoder-only autoregressive backbone.

**Key contributions**:
- Presents BAGEL, an open decoder-only unified model natively supporting understanding and generation.
- Significantly outperforms open-source unified models on standard generation and understanding benchmarks.
- Shows emerging abilities: free-form image manipulation, future frame prediction, 3D manipulation, world navigation.
- Releases key findings, pretraining details, data protocol, code, and checkpoints.

**Why it matters**: It ties unified multimodal pretraining on scaled interleaved data to emergent reasoning, giving the open community a reproducible, capable base model.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（統一多模態 RL 框架）—— BAGEL 這類統一基礎模型正是 RL 後訓練可施加的對象，用以進一步對齊理解／生成行為。13 Karpathy 觀點 —— 與其「規模化資料驅動湧現能力」的觀察高度呼應。
- **同領域**：屬「統一理解+生成」趨勢；與 Janus-Pro（解耦視覺編碼 AR）、Emu3（純 next-token）、Show-o（AR+離散擴散）並列。BAGEL 特別強調 decoder-only 在大規模交錯資料下的「湧現多模態推理」，是此趨勢的代表性開源工作。
