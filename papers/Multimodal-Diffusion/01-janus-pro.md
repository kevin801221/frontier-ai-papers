# Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling

> 領域：Multimodal / Diffusion（多模態與擴散生成）｜ arXiv [2501.17811](https://arxiv.org/abs/2501.17811) ｜ 發表 2025-01-29 ｜ [PDF](https://arxiv.org/pdf/2501.17811)

| 項目 | 內容 |
|------|------|
| 標題 | Janus-Pro: Unified Multimodal Understanding and Generation with Data and Model Scaling |
| 作者 | Xiaokang Chen, Zhiyu Wu, Xingchao Liu, et al. |
| 發表 | 2025-01-29（arXiv 2501.17811） |
| 領域 | Multimodal / Diffusion（多模態理解生成、擴散模型） |
| 一句話定位 | 2025-01｜解耦視覺編碼的統一理解+生成 |
| 連結 | [Abstract](https://arxiv.org/abs/2501.17811) ・ [PDF](https://arxiv.org/pdf/2501.17811) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：統一理解與生成的單一多模態模型常面臨「理解」與「生成」需要不同視覺特徵、互相干擾的矛盾，且早期版本（Janus）在文生圖的指令跟隨與生成穩定度上仍有不足。

**方法**：Janus-Pro 是前作 Janus 的進階版，延續「解耦視覺編碼」的核心設計——讓多模態理解與圖像生成各自使用獨立的視覺編碼路徑，再由同一個自回歸（autoregressive）Transformer 統合處理。本次主要從三個面向改進：(1) 優化的訓練策略；(2) 擴充的訓練資料；(3) 放大模型規模。屬於「統一理解+生成」模型，採自回歸架構（而非以擴散為主幹）。

**關鍵貢獻**：
- 沿用解耦視覺編碼設計，避免理解與生成任務互相干擾。
- 透過優化訓練策略、擴充資料、放大模型，同時提升多模態理解與文生圖指令跟隨能力。
- 增強了文生圖生成的穩定性。
- 開源程式碼與模型，方便社群延伸研究。

**為什麼重要**：它示範了「資料 + 模型規模化」如何在統一架構下同時拉高理解與生成兩端的表現，成為開源統一多模態模型的重要代表，也為後續同類研究提供方向。

## 🇬🇧 English Summary

**Problem**: A single model that unifies multimodal understanding and generation often suffers because understanding and generation favor different visual features, causing interference; the earlier Janus also lagged in text-to-image instruction-following and stability.

**Approach**: Janus-Pro is an advanced version of Janus that keeps the decoupled visual-encoding design (separate encoding paths for understanding vs. image generation) under one autoregressive transformer. It improves along three axes: (1) an optimized training strategy, (2) expanded training data, and (3) scaling to a larger model. It is a unified understanding-plus-generation model built on an autoregressive (not diffusion-backbone) design.

**Key contributions**:
- Retains decoupled visual encoding to avoid task interference.
- Boosts both multimodal understanding and text-to-image instruction-following via better training, more data, and larger scale.
- Improves stability of text-to-image generation.
- Releases code and models publicly.

**Why it matters**: It shows how data and model scaling lift both understanding and generation within one unified architecture, serving as a leading open-source reference for unified multimodal models.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（統一多模態 RL 框架）—— Janus-Pro 提供了「解耦編碼的統一理解+生成」骨幹，可作為 UniRL 等 RL 後訓練方法的基座模型。13 Karpathy 觀點 —— 呼應其「以單一通用模型統合多任務、用規模化驅動能力」的思路。
- **同領域**：與 BAGEL（統一預訓練湧現能力）、Emu3（純 next-token 統一）、Show-o（AR+離散擴散）同屬「統一理解+生成」趨勢；Janus-Pro 走的是「自回歸 + 解耦視覺編碼」路線，與 Emu3 的全 token、Show-o 的混合擴散形成對比。
