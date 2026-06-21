# DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models

> 領域：RL / Post-training ｜ arXiv [2402.03300](https://arxiv.org/abs/2402.03300) ｜ 發表 2024-02-05 ｜ [PDF](https://arxiv.org/pdf/2402.03300)

| 項目 | 內容 |
|------|------|
| 標題 | DeepSeekMath: Pushing the Limits of Mathematical Reasoning in Open Language Models |
| 作者 | Zhihong Shao, Peiyi Wang, Qihao Zhu, et al. |
| 發表 | 2024-02-05（arXiv 2402.03300） |
| 領域 | RL / Post-training（強化學習與後訓練） |
| 一句話定位 | 2024-02｜GRPO 演算法奠基之作(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2402.03300) ・ [PDF](https://arxiv.org/pdf/2402.03300) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：數學推理因其結構化、多步驟的本質，對語言模型是一大挑戰。如何在不依賴外部工具與投票技巧下，讓開源小模型逼近頂尖閉源模型的數學能力？

**方法**：作者以 DeepSeek-Coder-Base-v1.5 7B 為起點，繼續預訓練 1200 億個與數學相關的 token（來自 Common Crawl，並搭配自然語言與程式碼資料），其中關鍵是一套精心設計的資料篩選流程，從公開網路資料中挖掘高品質數學語料。後訓練階段提出 **GRPO（Group Relative Policy Optimization）**，這是 PPO 的變體：透過同一題目的多個取樣回覆估計群組相對優勢，省去獨立的 value model，因而大幅降低 PPO 的記憶體佔用，同時強化數學推理能力。

**關鍵貢獻**：
- 提出 GRPO 演算法：以群組相對優勢取代 critic，降低記憶體並提升推理。
- 設計可迭代的網路數學資料篩選管線，證明公開資料的潛力。
- DeepSeekMath 7B 在競賽級 MATH 上達 51.7%（無工具、無投票），逼近 Gemini-Ultra 與 GPT-4。
- 64 樣本自洽（self-consistency）可進一步達 60.9%。

**為什麼重要**：GRPO 後續成為 DeepSeek-R1 等 reasoning model 的核心 RL 演算法，是理解當代 RLVR / RL post-training 浪潮的起點，幾乎是必讀基礎。

## 🇬🇧 English Summary

**Problem**: Mathematical reasoning is hard for language models due to its structured, multi-step nature. Can an open 7B model approach top closed models on competition math without external tools or voting?

**Approach**: The authors continue pre-training DeepSeek-Coder-Base-v1.5 7B on 120B math-related tokens mined from Common Crawl via a carefully engineered data-selection pipeline, mixed with natural language and code. For post-training they introduce **GRPO (Group Relative Policy Optimization)**, a PPO variant that estimates advantages from a group of sampled responses to the same prompt, removing the separate value model and thereby cutting PPO's memory cost while boosting reasoning.

**Key contributions**:
- Introduces GRPO, replacing the critic with group-relative advantages.
- Builds an iterative web math data-selection pipeline showing the value of public data.
- DeepSeekMath 7B reaches 51.7% on MATH without tools or voting, approaching Gemini-Ultra and GPT-4.
- Self-consistency over 64 samples raises this to 60.9%.

**Why it matters**: GRPO became the core RL algorithm behind later reasoning models like DeepSeek-R1, making this foundational reading for the modern RLVR / RL post-training wave.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（擴散+語言同一 RL loop，與本文同屬把 RL 當訓練主軸的思路）、14 Hands-on Modern RL 實戰書（GRPO 是書中核心演算法之一）、09 LangChain RubricMiddleware（同樣關注以可驗證/規則化的 reward 引導模型行為）。
- **同領域**：02 DAPO、03 Dr. GRPO 皆直接改良或修正 GRPO；05 Tulu 3 的 RLVR 與本文的可驗證獎勵精神一脈相承。
