# Gemma 3 Technical Report

> 領域：LLM ｜ arXiv [2503.19786](https://arxiv.org/abs/2503.19786) ｜ 發表 2025-03-25 ｜ [PDF](https://arxiv.org/pdf/2503.19786)

| 項目 | 內容 |
|------|------|
| 標題 | Gemma 3 Technical Report |
| 作者 | Gemma Team, Aishwarya Kamath, Johan Ferret, et al. |
| 發表 | 2025-03-25（arXiv 2503.19786） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2025-03｜Google 開源多模態小模型 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.19786) ・ [PDF](https://arxiv.org/pdf/2503.19786) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：輕量級開源模型需要在小尺寸下兼顧多模態理解、長上下文與多語言能力，同時長上下文常導致 KV-cache 記憶體爆炸，限制了實際部署。

**方法**：Gemma 3 是 Gemma 家族的多模態版本，參數規模從 1B 到 27B。新增視覺理解能力、擴大語言覆蓋、並支援至少 128K tokens 的長上下文。為控制 KV-cache 記憶體，調整架構——提高局部（local）對全域（global）注意力層的比例，並將局部注意力的跨度保持短小。模型以蒸餾（distillation）訓練，並採用新的後訓練配方。

**關鍵貢獻**：
- 為 Gemma 家族加入視覺理解（多模態），並擴展語言覆蓋與至少 128K 長上下文。
- 透過提高 local/global 注意力層比例、縮短局部注意力跨度，緩解長上下文的 KV-cache 記憶體爆炸。
- 以蒸餾訓練，預訓練與指令微調版本皆優於 Gemma 2。
- 新後訓練配方顯著改善數學、聊天、指令遵循與多語言能力（如 Gemma3-4B-IT 可與 Gemma2-27B-IT 相當），並全數開源釋出。

**為什麼重要**：在 2025 年「小而強」的開源趨勢中，Gemma 3 把多模態與長上下文帶進可在單機部署的小尺寸模型，並針對長上下文記憶體瓶頸提出實用的注意力架構解法。

## 🇬🇧 English Summary

**Problem**: Lightweight open models need multimodal understanding, long context, and multilingual ability at small scales—while long context tends to blow up KV-cache memory, limiting deployment.

**Approach**: Gemma 3 spans 1B–27B parameters, adding vision understanding, wider language coverage, and at least 128K-token context. To curb KV-cache growth, the architecture increases the ratio of local to global attention layers and keeps local attention spans short. Models are trained with distillation and a new post-training recipe.

**Key contributions**:
- Adds vision (multimodality), broader language coverage, and 128K+ context to Gemma.
- Mitigates long-context KV-cache blowup via more local-vs-global attention layers and short local spans.
- Trained with distillation; outperforms Gemma 2 for both pretrained and instruction-tuned versions.
- New post-training recipe boosts math, chat, instruction-following, and multilingual skills; all models released.

**Why it matters**: Amid the 2025 "small but strong" open-model trend, Gemma 3 brings multimodality and long context to deployable small models while offering a practical attention-architecture fix for long-context memory.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability — Gemma 3 的小尺寸 + 多模態 + 128K 長上下文非常適合本地部署與深度研究場景；其 KV-cache 優化對在有限記憶體跑長上下文 agent 特別實用。
- **同領域**：與 02 Qwen3、05 OLMo 2 同為 2025 開源模型陣營，但 Gemma 3 主打輕量多模態與長上下文記憶體效率，路線與專注推理 RL 的 01 R1、03 Kimi 互補。
