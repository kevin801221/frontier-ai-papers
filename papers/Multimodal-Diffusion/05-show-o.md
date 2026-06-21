# Show-o: One Single Transformer to Unify Multimodal Understanding and Generation

> 領域：Multimodal / Diffusion（多模態與擴散生成）｜ arXiv [2408.12528](https://arxiv.org/abs/2408.12528) ｜ 發表 2024-08-22 ｜ [PDF](https://arxiv.org/pdf/2408.12528)

| 項目 | 內容 |
|------|------|
| 標題 | Show-o: One Single Transformer to Unify Multimodal Understanding and Generation |
| 作者 | Jinheng Xie, Weijia Mao, Zechen Bai, et al. |
| 發表 | 2024-08-22（arXiv 2408.12528） |
| 領域 | Multimodal / Diffusion（多模態理解生成、擴散模型） |
| 一句話定位 | 2024-08｜單一 Transformer 統一理解與生成 |
| 連結 | [Abstract](https://arxiv.org/abs/2408.12528) ・ [PDF](https://arxiv.org/pdf/2408.12528) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：多模態的「理解」偏好自回歸式的離散 token 預測，「生成」（尤其影像）則常以擴散模型見長。能否用單一 Transformer 同時把兩種範式優雅地統合，靈活處理各種、甚至混合模態的輸入與輸出？

**方法**：Show-o 提出一個統一 Transformer，與「全自回歸」模型不同，它把自回歸（autoregressive）與（離散）擴散建模融合在同一個模型中，依輸入／輸出模態自適應地切換處理方式。如此一來，單一模型即可靈活支援多種視覺語言任務：視覺問答（VQA）、文生圖、文字引導的圖像修補／外推（inpainting/extrapolation），以及混合模態生成。它屬於「統一理解+生成」模型，技術上是「自回歸 + 離散擴散」的混合路線。

**關鍵貢獻**：
- 以單一 Transformer 統一多模態理解與生成。
- 創新地結合自回歸與離散擴散建模，自適應處理多樣與混合模態的輸入輸出。
- 靈活支援 VQA、文生圖、文字引導 inpainting/extrapolation、混合模態生成等多種任務。
- 在多個基準上，相對於參數量相當或更大的專用理解／生成模型，達到相當或更佳表現；並開源程式碼與模型。

**為什麼重要**：它示範「自回歸理解 + 離散擴散生成」可在同一個 Transformer 中共存，為下一代統一多模態基礎模型提供一條兼顧兩種建模優勢的設計路徑。

## 🇬🇧 English Summary

**Problem**: Multimodal understanding favors autoregressive discrete-token prediction, while (image) generation is strong with diffusion. Can a single transformer elegantly unify both paradigms to handle varied and mixed-modality inputs and outputs?

**Approach**: Show-o is a unified transformer that, unlike fully autoregressive models, fuses autoregressive and (discrete) diffusion modeling in one model, adaptively switching by modality. A single model flexibly supports many vision-language tasks: visual question answering, text-to-image generation, text-guided inpainting/extrapolation, and mixed-modality generation. It is a unified understanding-plus-generation model on a hybrid autoregressive + discrete-diffusion design.

**Key contributions**:
- Unifies multimodal understanding and generation in one transformer.
- Combines autoregressive and discrete diffusion modeling adaptively for mixed modalities.
- Supports VQA, text-to-image, text-guided inpainting/extrapolation, and mixed-modality generation.
- Matches or beats comparable or larger specialized models across benchmarks; code and models released.

**Why it matters**: It shows autoregressive understanding and discrete-diffusion generation can coexist in one transformer, offering a design that blends both modeling strengths for next-gen unified multimodal foundation models.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（統一多模態 RL 框架）—— Show-o 的「AR+擴散」統一介面適合作為 RL 後訓練統一對齊理解與生成行為的基座。13 Karpathy 觀點 —— 呼應其「以單一通用模型優雅統合多任務」的取向。
- **同領域**：在統一理解+生成趨勢中，Show-o 走「自回歸 + 離散擴散」混合路線，與 Emu3／Janus-Pro 的純自回歸（token）、Lumina-Image 2.0 的純擴散生成形成對照；BAGEL 則以 decoder-only 規模化交錯資料延伸，共同勾勒出此領域的方法光譜。
