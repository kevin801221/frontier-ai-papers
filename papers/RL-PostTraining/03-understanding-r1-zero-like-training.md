# Understanding R1-Zero-Like Training: A Critical Perspective

> 領域：RL / Post-training ｜ arXiv [2503.20783](https://arxiv.org/abs/2503.20783) ｜ 發表 2025-03-26 ｜ [PDF](https://arxiv.org/pdf/2503.20783)

| 項目 | 內容 |
|------|------|
| 標題 | Understanding R1-Zero-Like Training: A Critical Perspective |
| 作者 | Zichen Liu, Changyu Chen, Wenjun Li, et al. |
| 發表 | 2025-03-26（arXiv 2503.20783） |
| 領域 | RL / Post-training（強化學習與後訓練） |
| 一句話定位 | 2025-03｜批判性解析 R1-Zero 訓練(Dr. GRPO) |
| 連結 | [Abstract](https://arxiv.org/abs/2503.20783) ・ [PDF](https://arxiv.org/pdf/2503.20783) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：DeepSeek-R1-Zero 證明大規模 RL 可不經 SFT 直接提升推理能力，但「R1-Zero 式訓練」到底為何有效？基礎模型與 RL 各自貢獻多少？其中是否藏有被忽略的偏差？

**方法**：作者批判性地拆解 R1-Zero 式訓練的兩大核心——基礎模型與 RL。他們檢視多種 base model（含 DeepSeek-V3-Base），分析預訓練特性如何影響 RL 表現，發現 DeepSeek-V3-Base 已展現「Aha moment」，而 Qwen2.5 base 即使沒有 prompt template 也具備強推理能力，暗示預訓練偏差。更重要的是，他們指出 **GRPO** 存在一項最佳化偏差：會人為地拉長回覆長度（尤其是錯誤輸出）。為此提出 **Dr. GRPO**，一種無偏的最佳化方法，提升 token 效率同時維持推理表現。

**關鍵貢獻**：
- 系統性分析 base model 的預訓練偏差如何影響 R1-Zero 式 RL。
- 揭露 GRPO 會偏向增長回覆長度（特別是錯誤答案）的最佳化偏差。
- 提出 Dr. GRPO，無偏修正並提升 token 效率。
- 提出極簡 R1-Zero 配方，7B base 在 AIME 2024 達 43.3%，創新 SOTA。

**為什麼重要**：本文以批判視角校正了社群對 R1-Zero / GRPO 的盲點，Dr. GRPO 成為後續高效 RL 訓練的重要參考，程式碼亦已開源。

## 🇬🇧 English Summary

**Problem**: DeepSeek-R1-Zero showed that large-scale RL can boost reasoning without SFT, but why does "R1-Zero-like" training work, how much comes from the base model vs. RL, and are there hidden biases?

**Approach**: The authors critically dissect the two core components — base models and RL. Examining a range of base models including DeepSeek-V3-Base, they find DeepSeek-V3-Base already shows an "Aha moment," while Qwen2.5 base models reason strongly even without prompt templates, hinting at pretraining biases. Crucially, they identify an optimization bias in **GRPO** that artificially inflates response length (especially for incorrect outputs), and propose **Dr. GRPO**, an unbiased method improving token efficiency while preserving reasoning.

**Key contributions**:
- Systematically analyzes how base-model pretraining biases shape R1-Zero-like RL.
- Reveals GRPO's bias toward longer responses, particularly for wrong answers.
- Proposes Dr. GRPO, an unbiased correction improving token efficiency.
- A minimalist R1-Zero recipe reaches 43.3% on AIME 2024 with a 7B base, a new SOTA.

**Why it matters**: This critical study corrects community blind spots about R1-Zero / GRPO, and Dr. GRPO becomes a key reference for efficient RL training; the code is open-sourced.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（同樣探討 RL loop 的設計與偏差）、14 Hands-on Modern RL 實戰書（Dr. GRPO 為理解 GRPO 偏差的延伸教材）、09 LangChain RubricMiddleware（兩者都關注 reward 設計如何反向塑形不期望的模型行為，如冗長輸出）。
- **同領域**：01 DeepSeekMath（GRPO 原型，本文的修正對象）、02 DAPO（另一條修正 GRPO 偏差的路線）。
