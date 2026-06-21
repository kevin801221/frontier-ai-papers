# VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks

> 領域：RL / Post-training ｜ arXiv [2504.05118](https://arxiv.org/abs/2504.05118) ｜ 發表 2025-04-07 ｜ [PDF](https://arxiv.org/pdf/2504.05118)

| 項目 | 內容 |
|------|------|
| 標題 | VAPO: Efficient and Reliable Reinforcement Learning for Advanced Reasoning Tasks |
| 作者 | Yu Yue, Yufeng Yuan, Qiying Yu, et al. |
| 發表 | 2025-04-07（arXiv 2504.05118） |
| 領域 | RL / Post-training（強化學習與後訓練） |
| 一句話定位 | 2025-04｜value-based RL 用於長推理 |
| 連結 | [Abstract](https://arxiv.org/abs/2504.05118) ・ [PDF](https://arxiv.org/pdf/2504.05118) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：長思維鏈（long-CoT）推理任務上，value-based 強化學習常受三大難題所困——value model 偏差、序列長度異質、以及獎勵訊號稀疏。能否打造一個穩定、高效又可靠的 value-based RL 框架？

**方法**：作者提出 **VAPO（Value-based Augmented Proximal Policy Optimization）**，這是專為推理模型設計、走 value-based 路線的 PPO 增強框架。針對上述三大挑戰做系統性設計，提供整合式解法，有效緩解 value model 偏差、處理長短不一的序列、並應對稀疏獎勵。VAPO 以 Qwen 32B 預訓練模型為基礎，在 AIME 2024 上取得 60.4 分。

**關鍵貢獻**：
- 提出 VAPO，把 value-based RL 系統化應用於 long-CoT 推理。
- 點出並逐一緩解 value model 偏差、序列長度異質、獎勵稀疏三大挑戰。
- 在 AIME 2024 達 60.4 分，較 DeepSeek-R1-Zero-Qwen-32B 與 DAPO 高出 10 分以上。
- 訓練穩定高效：僅 5,000 步即達 SOTA，多次獨立執行皆無崩潰。

**為什麼重要**：在 GRPO/DAPO 等 value-free（群組相對）方法當道之際，VAPO 證明妥善設計的 value-based RL 同樣能在長推理上達到 SOTA，且更穩定，重新打開 value function 在 LLM RL 的可能性。

## 🇬🇧 English Summary

**Problem**: On long chain-of-thought (long-CoT) reasoning, value-based RL is plagued by three issues — value model bias, heterogeneous sequence lengths, and sparse reward signals. Can we build a stable, efficient, reliable value-based RL framework?

**Approach**: The authors propose **VAPO (Value-based Augmented Proximal Policy Optimization)**, a PPO-augmented framework tailored to reasoning models within the value-based paradigm. Through systematic design it offers an integrated solution that alleviates value-model bias, handles heterogeneous sequence lengths, and copes with sparse rewards. Built on the Qwen 32B pretrained model, VAPO scores 60.4 on AIME 2024.

**Key contributions**:
- Introduces VAPO, systematically applying value-based RL to long-CoT reasoning.
- Identifies and mitigates value-model bias, heterogeneous sequence lengths, and reward sparsity.
- Scores 60.4 on AIME 2024, over 10 points above DeepSeek-R1-Zero-Qwen-32B and DAPO.
- Trains stably and efficiently: reaches SOTA in just 5,000 steps with no crashes across runs.

**Why it matters**: Amid the dominance of value-free (group-relative) methods like GRPO/DAPO, VAPO shows that well-designed value-based RL can also reach SOTA on long reasoning — and more stably — reopening the role of value functions in LLM RL.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（同為探索 RL 訓練框架設計的工作）、14 Hands-on Modern RL 實戰書（VAPO 屬 PPO/value-based 路線，補足書中 critic-based 方法的當代案例）、09 LangChain RubricMiddleware（皆關注如何讓稀疏/不穩定的 reward 訊號更可靠地引導模型）。
- **同領域**：02 DAPO（同團隊、value-free 對照組，VAPO 直接與其比較）、01 DeepSeekMath（GRPO 為 value-free 路線的代表，與 VAPO 形成對比）。
