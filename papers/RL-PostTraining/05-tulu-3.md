# Tulu 3: Pushing Frontiers in Open Language Model Post-Training

> 領域：RL / Post-training ｜ arXiv [2411.15124](https://arxiv.org/abs/2411.15124) ｜ 發表 2024-11-22 ｜ [PDF](https://arxiv.org/pdf/2411.15124)

| 項目 | 內容 |
|------|------|
| 標題 | Tulu 3: Pushing Frontiers in Open Language Model Post-Training |
| 作者 | Nathan Lambert, Jacob Morrison, Valentina Pyatkin, et al. |
| 發表 | 2024-11-22（arXiv 2411.15124） |
| 領域 | RL / Post-training（強化學習與後訓練） |
| 一句話定位 | 2024-11｜開放後訓練完整配方(SFT+DPO+RLVR) |
| 連結 | [Abstract](https://arxiv.org/abs/2411.15124) ・ [PDF](https://arxiv.org/pdf/2411.15124) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：後訓練（post-training）是現代語言模型解鎖新技能、修正行為的關鍵，但開源配方遠落後於閉源；其中最重要、也最不透明的，正是訓練資料與流程本身。如何提供一套完全公開、達 SOTA 的後訓練配方？

**方法**：作者推出 **Tulu 3**，一個完全開放、基於 Llama 3.1 base 的後訓練模型家族，同時釋出資料、程式碼與訓練配方。訓練流程結合監督式微調（SFT）、直接偏好最佳化（DPO），以及一項新方法 **RLVR（Reinforcement Learning with Verifiable Rewards，可驗證獎勵的強化學習）**。論文還提出含開發集與未見集的多任務評測架構、標準化 benchmark 實作，以及對既有開源資料集的大量去汙染（decontamination），並誠實討論哪些方法未能穩定提升效能。

**關鍵貢獻**：
- 提出 SFT + DPO + RLVR 的完整現代後訓練配方並全部開源。
- 引入 RLVR：以可自動驗證的獎勵（如答案正確性）做 RL。
- 建立含 dev / unseen 的多任務評測機制與資料去汙染工具。
- Tulu 3 超越 Llama 3.1、Qwen 2.5、Mistral 的 instruct 版，甚至勝過 GPT-4o-mini、Claude 3.5-Haiku 等閉源模型。

**為什麼重要**：Tulu 3 把後訓練從「黑箱」變成可複製的公開配方，RLVR 也成為連結 SFT/DPO 與可驗證獎勵 RL 的關鍵橋樑，是開源 post-training 的標竿之作。

## 🇬🇧 English Summary

**Problem**: Post-training unlocks new skills and refines behavior in modern LLMs, but open recipes lag behind proprietary ones — and the data and recipes themselves are the most important yet least transparent pieces. How can we provide a fully open, SOTA post-training recipe?

**Approach**: The authors release **Tulu 3**, a fully open family of post-trained models built on Llama 3.1, along with data, code, and recipes. The pipeline combines supervised finetuning (SFT), Direct Preference Optimization (DPO), and a novel method, **RLVR (Reinforcement Learning with Verifiable Rewards)**. They also introduce a multi-task evaluation scheme with development and unseen splits, standardized benchmarks, substantial decontamination of open datasets, and an honest discussion of methods that did not reliably help.

**Key contributions**:
- A complete, fully open modern post-training recipe combining SFT + DPO + RLVR.
- Introduces RLVR, doing RL against automatically verifiable rewards (e.g., answer correctness).
- Builds a multi-task eval scheme with dev/unseen splits plus data decontamination tooling.
- Tulu 3 surpasses instruct versions of Llama 3.1, Qwen 2.5, Mistral, and even closed models like GPT-4o-mini and Claude 3.5-Haiku.

**Why it matters**: Tulu 3 turns post-training from a black box into a reproducible open recipe, and RLVR becomes a key bridge between SFT/DPO and verifiable-reward RL — a benchmark work for open post-training.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：08 UniRL（同樣探討把 RL 納入統一訓練流程）、14 Hands-on Modern RL 實戰書（Tulu 3 的 SFT→DPO→RLVR 流水線正是書中後訓練實作主線）、09 LangChain RubricMiddleware（RLVR 的「可驗證獎勵」與 rubric-based 評分高度同源，皆以明確規則做 reward）。
- **同領域**：01 DeepSeekMath、02 DAPO、03 Dr. GRPO、04 VAPO（這些演算法均可作為 RLVR 階段的最佳化方法）。
