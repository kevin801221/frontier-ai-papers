# Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models

> 領域：VLM（視覺語言模型）｜ arXiv [2409.17146](https://arxiv.org/abs/2409.17146) ｜ 發表 2024-09-25 ｜ [PDF](https://arxiv.org/pdf/2409.17146)

| 項目 | 內容 |
|------|------|
| 標題 | Molmo and PixMo: Open Weights and Open Data for State-of-the-Art Vision-Language Models |
| 作者 | Matt Deitke, Christopher Clark, Sangho Lee, et al. |
| 發表 | 2024-09-25（arXiv 2409.17146） |
| 領域 | VLM（視覺語言模型 Vision-Language Model） |
| 一句話定位 | 2024-09｜全開放權重與資料的 VLM 代表 |
| 連結 | [Abstract](https://arxiv.org/abs/2409.17146) ・ [PDF](https://arxiv.org/pdf/2409.17146) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：當今最強的 VLM 多為專有模型，而領先的開源權重模型又高度依賴從專有 VLM 蒸餾出的合成資料，等於把封閉模型「再封裝」成開放模型。社群因此缺乏「如何從零打造高效能 VLM」的基礎知識。

**方法**：作者提出 Molmo 系列 VLM，核心貢獻是一組全新資料集 PixMo——包含用於預訓練的高細節影像描述資料、用於微調的自由形式影像問答資料，以及創新的 2D 指向（pointing）資料集，且全程不使用任何外部 VLM 來生成資料。成功關鍵在於審慎的建模選擇、調校良好的訓練流程，以及最關鍵的——自行蒐集的高品質資料集。

**關鍵貢獻**：
- PixMo 資料集：高細節圖說（預訓練）＋自由形式影像問答（微調）＋創新 2D pointing 資料，完全不依賴外部 VLM。
- 提供從零打造高效能 VLM 的基礎知識，破除「蒸餾封閉模型」的依賴。
- 最佳的 72B 模型在開放權重＋開放資料類別中領先群倫。
- 在學術基準與大規模人類評測上勝過 Claude 3.5 Sonnet、Gemini 1.5 Pro/Flash，僅次於 GPT-4o；模型、資料、程式碼全部開放。

**為什麼重要**：它真正做到「開放權重＋開放資料」，且不靠蒸餾專有模型就達到頂尖水準，為社群提供可複現、可學習的 VLM 建構配方，是開放 VLM 研究的里程碑。

## 🇬🇧 English Summary

**Problem**: The strongest VLMs are proprietary, and leading open-weight models rely on synthetic data distilled from proprietary VLMs—effectively repackaging closed models. The community lacks foundational knowledge on building performant VLMs from scratch.

**Approach**: The authors present Molmo, with the key contribution being PixMo—new datasets including highly detailed image captions for pre-training, free-form image Q&A for fine-tuning, and an innovative 2D pointing dataset, all collected without any external VLM. Success hinges on careful modeling choices, a well-tuned pipeline, and high-quality self-collected data.

**Key contributions**:
- PixMo datasets (detailed captions, free-form Q&A, 2D pointing) built without external VLMs.
- Foundational know-how for building VLMs from scratch, breaking the distillation dependency.
- Best-in-class 72B model leads among open-weight-and-data models.
- Outperforms Claude 3.5 Sonnet and Gemini 1.5 Pro/Flash, second only to GPT-4o; weights, data, and code fully released.

**Why it matters**: It achieves true open weights and open data at SOTA level without distilling proprietary models, offering a reproducible recipe—a milestone for open VLM research.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關。Molmo 的 2D pointing 與圖文理解能力呼應「04 LlamaIndex 多模態文件」的視覺內容解析；其開放資料理念與「08 UniRL 多模態」對透明、可複現多模態研究的精神相通。
- **同領域**：與本批 InternVL3 同樣高舉「開放資料＋開放權重」大旗（PixMo vs InternVL3 釋出資料），共同推動開放 VLM 生態，不依賴蒸餾封閉模型。
