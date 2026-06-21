# Lumina-Image 2.0: A Unified and Efficient Image Generative Framework

> 領域：Multimodal / Diffusion（多模態與擴散生成）｜ arXiv [2503.21758](https://arxiv.org/abs/2503.21758) ｜ 發表 2025-03-27 ｜ [PDF](https://arxiv.org/pdf/2503.21758)

| 項目 | 內容 |
|------|------|
| 標題 | Lumina-Image 2.0: A Unified and Efficient Image Generative Framework |
| 作者 | Qi Qin, Le Zhuo, Yi Xin, et al. |
| 發表 | 2025-03-27（arXiv 2503.21758） |
| 領域 | Multimodal / Diffusion（多模態理解生成、擴散模型） |
| 一句話定位 | 2025-03｜統一高效文生圖 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.21758) ・ [PDF](https://arxiv.org/pdf/2503.21758) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：文生圖（text-to-image）模型如何在「文字—圖像跨模態互動」與「訓練／推論效率」之間取得更好平衡，並維持高品質與良好的提示詞遵循（prompt adherence）。

**方法**：Lumina-Image 2.0 是 Lumina-Next 的進階版文生圖框架，建立在兩大原則上。(1) 統一（Unification）：採用統一架構 Unified Next-DiT，把文字與圖像 token 視為單一聯合序列，達成自然的跨模態互動並便於任務擴展；同時引入專為 T2I 設計的統一描述系統 Unified Captioner (UniCap)，產生語意對齊良好、完整準確的圖文配對，加速收斂並提升提示詞遵循。(2) 效率（Efficiency）：採多階段漸進式訓練策略，並引入不犧牲畫質的推論加速技術。屬於以擴散（DiT，diffusion transformer）為主幹的「純生成」文生圖模型。

**關鍵貢獻**：
- 提出 Unified Next-DiT，將文字與圖像 token 當作聯合序列處理，促成跨模態互動與任務擴展。
- 引入 UniCap 統一描述系統，提供高品質圖文對以加速收斂、增強提示詞遵循。
- 設計多階段漸進式訓練與推論加速，提升整體效率。
- 僅以 2.6B 參數即在學術基準與公開文生圖競技場展現強勁表現，凸顯可擴展性與設計效率；並開源訓練細節、程式碼與模型。

**為什麼重要**：它說明高效設計（小參數量 + 高品質 captioner + 漸進訓練）也能達到強文生圖效果，對追求性價比的擴散生成框架具參考價值。

## 🇬🇧 English Summary

**Problem**: How can a text-to-image model better balance cross-modal text-image interaction with training/inference efficiency, while keeping high quality and strong prompt adherence?

**Approach**: Lumina-Image 2.0, an advanced T2I framework over Lumina-Next, builds on two principles. (1) Unification: a Unified Next-DiT architecture treats text and image tokens as one joint sequence for natural cross-modal interaction and easy task expansion, plus a Unified Captioner (UniCap) tailored for T2I that produces comprehensive, well-aligned captions to speed convergence and prompt adherence. (2) Efficiency: multi-stage progressive training and inference-acceleration techniques without quality loss. It is a diffusion-transformer (DiT)-backbone, generation-only T2I model.

**Key contributions**:
- Unified Next-DiT treating text and image tokens as a joint sequence.
- UniCap captioning system for high-quality text-image pairs.
- Multi-stage progressive training and inference acceleration.
- Strong performance with only 2.6B parameters; code and models released.

**Why it matters**: It demonstrates that efficient design (compact size, strong captioner, progressive training) can deliver competitive T2I quality, a useful reference for cost-effective diffusion generation.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（統一多模態 RL 框架）—— Lumina-Image 2.0 為高品質生成端的代表，可作為「生成」能力的對照與被對齊對象。13 Karpathy 觀點 —— 呼應其重視「簡潔、高效、目標驅動」的工程哲學（小模型 + 好資料勝過盲目堆參數）。
- **同領域**：與 Janus-Pro / BAGEL / Emu3 / Show-o 不同，Lumina-Image 2.0 是「純生成」的文生圖框架（非統一理解+生成），主幹採 diffusion（DiT）；可作為統一模型在「生成品質」上的對照基準，凸顯擴散路線在純文生圖任務的效率優勢。
