# DAPO: An Open-Source LLM Reinforcement Learning System at Scale

> 領域：RL / Post-training ｜ arXiv [2503.14476](https://arxiv.org/abs/2503.14476) ｜ 發表 2025-03-18 ｜ [PDF](https://arxiv.org/pdf/2503.14476)

| 項目 | 內容 |
|------|------|
| 標題 | DAPO: An Open-Source LLM Reinforcement Learning System at Scale |
| 作者 | Qiying Yu, Zheng Zhang, Ruofei Zhu, et al. |
| 發表 | 2025-03-18（arXiv 2503.14476） |
| 領域 | RL / Post-training（強化學習與後訓練） |
| 一句話定位 | 2025-03｜開源大規模 LLM RL 系統與技巧 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.14476) ・ [PDF](https://arxiv.org/pdf/2503.14476) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：推理型 LLM（如 OpenAI o1、DeepSeek R1）的 RL 訓練細節大多被隱藏，社群難以重現其結果。如何打造一套完全開源、可規模化、可重現的 LLM RL 系統？

**方法**：作者提出 **DAPO（Decoupled Clip and Dynamic Sampling Policy Optimization）**，在 GRPO 的基礎上引入四項關鍵技術，並完整開源訓練程式碼（建構於 verl 框架）、處理後的資料集與系統。論文點名「解耦 clip（Decoupled Clip）」與「動態取樣（Dynamic Sampling）」等技巧，使大規模 LLM RL 訓練得以穩定成功。實驗以 Qwen2.5-32B 基礎模型，在 AIME 2024 上取得 50 分。

**關鍵貢獻**：
- 提出 DAPO 演算法，含解耦 clip 與動態取樣等四項關鍵技巧。
- 以 Qwen2.5-32B base 在 AIME 2024 達到 50 分的 SOTA 級結果。
- 完全開源訓練程式碼（基於 verl）、精選處理過的資料集與整套系統。
- 揭露過往論文刻意保留的訓練細節，大幅提升可重現性。

**為什麼重要**：DAPO 把「閉門配方」攤在陽光下，讓學界與業界能真正動手復現大規模推理 RL，是開源 RL 基礎設施的重要里程碑。

## 🇬🇧 English Summary

**Problem**: State-of-the-art reasoning LLMs (OpenAI o1, DeepSeek R1) conceal their RL training details, so the community struggles to reproduce them. How can we build a fully open, scalable, reproducible LLM RL system?

**Approach**: The authors propose **DAPO (Decoupled Clip and Dynamic Sampling Policy Optimization)**, building on GRPO with four key techniques, and fully open-source the training code (on the verl framework), a curated dataset, and the system. Highlighted techniques include decoupled clipping and dynamic sampling, which make large-scale LLM RL stable and successful. Experiments use a Qwen2.5-32B base model.

**Key contributions**:
- Introduces the DAPO algorithm with four key techniques including decoupled clip and dynamic sampling.
- Achieves 50 points on AIME 2024 with a Qwen2.5-32B base model.
- Fully open-sources training code (verl-based), a carefully processed dataset, and the system.
- Reveals training details previously withheld, greatly improving reproducibility.

**Why it matters**: DAPO brings the "closed recipe" into the open, letting academia and industry actually reproduce large-scale reasoning RL — a milestone for open RL infrastructure.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（同樣把 RL 作為核心訓練 loop 的延伸）、14 Hands-on Modern RL 實戰書（DAPO/GRPO 皆為書中可動手實作的演算法）、09 LangChain RubricMiddleware（DAPO 的 outcome reward 與 rubric-based 評分共享「以明確獎勵塑形行為」的理念）。
- **同領域**：01 DeepSeekMath（GRPO 為 DAPO 的前身）、03 Dr. GRPO（同樣修正 GRPO 偏差）、04 VAPO（同團隊在 value-based 路線上的延伸對照）。
