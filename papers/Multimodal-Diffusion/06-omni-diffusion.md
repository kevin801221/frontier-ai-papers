# Omni-Diffusion: Unified Multimodal Understanding and Generation with Masked Discrete Diffusion

> 領域：Multimodal / Diffusion（多模態與擴散生成） ｜ arXiv [2603.06577](https://arxiv.org/abs/2603.06577) ｜ 發表 2026-03-06 ｜ [PDF](https://arxiv.org/pdf/2603.06577)

| 項目 | 內容 |
|------|------|
| 標題 | Omni-Diffusion: Unified Multimodal Understanding and Generation with Masked Discrete Diffusion |
| 作者 | Lijiang Li, Zuwei Long, Yunhang Shen, et al. |
| 發表 | 2026-03-06（arXiv 2603.06577） |
| 領域 | Multimodal / Diffusion（多模態與擴散生成） |
| 一句話定位 | 2026-03｜Omni-Diffusion，統一理解+生成的擴散多模態模型 |
| 連結 | [Abstract](https://arxiv.org/abs/2603.06577) ・ [PDF](https://arxiv.org/pdf/2603.06577) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：現今多模態大語言模型（MLLM）幾乎都以傳統自回歸（autoregressive）架構為骨幹，在架構設計上仍有很大空間去探索更有效、更高效的替代方案。離散擴散模型（discrete diffusion）近期已在視覺理解、影像生成等領域展現潛力，是否能成為多模態系統有力的新骨幹？

**方法**：作者提出 Omni-Diffusion，是**首個完全建立在 mask-based 離散擴散模型上的 any-to-any 多模態語言模型**，統一了文字、語音、影像之間的理解與生成。它以統一的 mask-based 離散擴散模型，直接捕捉離散多模態 token 上的聯合分布，不僅支援雙模態任務，也支援涉及多個模態的更複雜情境。

**關鍵貢獻**：
- 首個全擴散（mask-based 離散擴散）的 any-to-any 多模態語言模型。
- 以統一的離散擴散框架直接建模文字／語音／影像 token 的聯合分布。
- 同時支援雙模態與多模態的理解與生成任務。
- 在多樣 benchmark 上，相較處理兩種以上模態的既有多模態系統，達到超越或相當的表現。

**為什麼重要**：它示範了擴散模型作為多模態基礎模型骨幹的可行性，為跳脫自回歸主流、邁向下一代統一多模態基礎模型提供了一條具說服力的新路徑。

## 🇬🇧 English Summary

**Problem**: Today's MLLMs predominantly rely on an autoregressive backbone, leaving room to explore more effective and efficient alternatives. Discrete diffusion models have shown strong potential in visual understanding and image generation—could they serve as a promising backbone for multimodal systems?

**Approach**: The authors introduce Omni-Diffusion, the first any-to-any multimodal language model built entirely on mask-based discrete diffusion, unifying understanding and generation across text, speech, and images. A single mask-based discrete diffusion model directly captures the joint distribution over discrete multimodal tokens, supporting both bimodal and more complex multi-modal scenarios.

**Key contributions**:
- The first fully mask-based discrete-diffusion any-to-any multimodal language model.
- A unified discrete-diffusion framework modeling the joint distribution over text/speech/image tokens.
- Support for both bimodal and multi-modal understanding and generation.
- Outperforms or matches existing multimodal systems handling two or more modalities across diverse benchmarks.

**Why it matters**: It demonstrates diffusion as a viable backbone for multimodal foundation models, offering a compelling alternative to the autoregressive mainstream for next-generation unified multimodal systems.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL、13 Karpathy 觀點。
- **同領域**：統一理解與生成的多模態方向，與 UniRL 等「統一框架」思路相互呼應。
