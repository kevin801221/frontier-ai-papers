# Kimi k1.5: Scaling Reinforcement Learning with LLMs

> 領域：LLM ｜ arXiv [2501.12599](https://arxiv.org/abs/2501.12599) ｜ 發表 2025-01-22 ｜ [PDF](https://arxiv.org/pdf/2501.12599)

| 項目 | 內容 |
|------|------|
| 標題 | Kimi k1.5: Scaling Reinforcement Learning with LLMs |
| 作者 | Kimi Team, Angang Du, Bofei Gao, et al. |
| 發表 | 2025-01-22（arXiv 2501.12599） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2025-01｜長思維鏈 RL 擴展，對標 o1 |
| 連結 | [Abstract](https://arxiv.org/abs/2501.12599) ・ [PDF](https://arxiv.org/pdf/2501.12599) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：以「下一個 token 預測」為核心的預訓練雖能有效擴展算力，卻受限於可用訓練資料量。擴展強化學習（RL）開啟了 AI 持續進步的新軸線——讓模型透過獎勵學會探索，等於自行擴增訓練資料；但先前公開研究尚未做出具競爭力的成果。

**方法**：Kimi k1.5 是以 RL 訓練的多模態 LLM，論文公開其 RL 訓練技術、多模態資料配方與基礎設施優化。核心要素是長上下文擴展（long context scaling）與改良的策略最佳化方法，建立一個簡潔有效的 RL 框架，不依賴蒙地卡羅樹搜尋（MCTS）、價值函數或過程獎勵模型（PRM）等複雜技術。此外提出 long2short 方法，用 long-CoT 技術去提升 short-CoT 模型。

**關鍵貢獻**：
- 公開可重現的 RL 訓練實務：技術、多模態資料配方與基礎設施優化。
- 以長上下文擴展與改良策略最佳化為關鍵，建立不依賴 MCTS／value function／PRM 的簡潔 RL 框架。
- 在多項基準與模態達到 SOTA 推理表現，水準對標 OpenAI o1（如 AIME 77.5、MATH 500 96.2）。
- 提出 long2short，將長思維鏈能力轉移到 short-CoT 模型，取得 SOTA 的 short-CoT 結果。

**為什麼重要**：與 DeepSeek-R1 同期，Kimi k1.5 證明「簡潔 RL + 長上下文」即可逼近頂尖閉源推理模型，並把長思維鏈能力有效壓縮回短鏈模型，對 2025 年推理模型的工程實務具參考價值。

## 🇬🇧 English Summary

**Problem**: Next-token pretraining scales compute but is bounded by available data. Scaling RL offers a new axis—letting LLMs expand their training data by learning to explore with rewards—yet prior published work had not produced competitive results.

**Approach**: Kimi k1.5 is a multimodal LLM trained with RL, with disclosed RL techniques, multimodal data recipes, and infrastructure optimizations. Long context scaling and improved policy optimization yield a simple, effective RL framework that avoids MCTS, value functions, and process reward models. A long2short method transfers long-CoT skills to short-CoT models.

**Key contributions**:
- Reports reproducible RL training practice: techniques, multimodal data recipes, infrastructure.
- Builds a simplistic RL framework without MCTS, value functions, or PRMs.
- Reaches SOTA reasoning across benchmarks/modalities, matching OpenAI o1 (e.g., AIME 77.5, MATH 500 96.2).
- Introduces long2short to deliver SOTA short-CoT reasoning results.

**Why it matters**: Concurrent with DeepSeek-R1, Kimi k1.5 shows simple RL plus long context can rival top closed reasoning models, and compresses long-CoT ability back into short-CoT models.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability — long2short 對「在本地有限算力下取得推理能力」極具啟發；其長上下文 RL 框架也是深度研究 agent 多步推理的基礎。
- **同領域**：與 01 DeepSeek-R1 同期同走 RL 推理、對標 o1，但 Kimi 強調簡潔框架與多模態；其 RL 經驗與 02 Qwen3 thinking 模式、05 OLMo 2 RLVR 後訓練相互呼應。
