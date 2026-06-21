# 2 OLMo 2 Furious

> 領域：LLM ｜ arXiv [2501.00656](https://arxiv.org/abs/2501.00656) ｜ 發表 2024-12-31 ｜ [PDF](https://arxiv.org/pdf/2501.00656)

| 項目 | 內容 |
|------|------|
| 標題 | 2 OLMo 2 Furious |
| 作者 | Team OLMo, Pete Walsh, Luca Soldaini, et al. |
| 發表 | 2024-12-31（arXiv 2501.00656） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2024-12｜全開放(資料+權重+流程)語言模型代表 |
| 連結 | [Abstract](https://arxiv.org/abs/2501.00656) ・ [PDF](https://arxiv.org/pdf/2501.00656) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：多數開源模型只釋出權重，訓練資料、流程與配方仍不透明，社群難以真正重現與研究。如何打造一個「完全開放」、且效能位於 compute 與表現 Pareto 前緣的語言模型，是本工作要解決的問題。

**方法**：OLMo 2 是新一代完全開放模型，提供 7B、13B、32B 的 dense 自回歸模型，並完整釋出權重、完整訓練資料、訓練程式碼與配方、訓練日誌與數千個中間檢查點。論文說明改良的模型架構與訓練配方，著重訓練穩定性與每 token 效率；更新的預訓練資料引入專門資料配方 Dolmino Mix 1124，於預訓練退火（annealing）階段以後期課程式訓練導入。後訓練則採用 Tülu 3 的最佳實踐，延伸出具可驗證獎勵的強化學習（RLVR）。

**關鍵貢獻**：
- 完全開放：權重、完整訓練資料、程式碼／配方、訓練日誌與數千個中間檢查點全數釋出。
- 改良架構與訓練配方，提升訓練穩定性與每 token 效率。
- 提出 Dolmino Mix 1124 資料配方，於退火階段以後期課程式訓練顯著提升下游能力。
- 採 Tülu 3 後訓練最佳實踐與 RLVR，base 模型位於效能／算力 Pareto 前緣，常匹敵或超越 Llama 3.1、Qwen 2.5、Gemma 2 等 open-weight 模型。

**為什麼重要**：在開源多半「只給權重」的 2024–2025 年，OLMo 2 樹立「真正全開放」的標竿——讓研究者能完整檢視並重現訓練全流程，對學術透明度與可重現性意義重大。

## 🇬🇧 English Summary

**Problem**: Most open models release only weights, leaving training data, recipes, and processes opaque—hindering true reproduction and research. The goal: a fully open model that sits on the performance-vs-compute Pareto frontier.

**Approach**: OLMo 2 offers dense 7B/13B/32B models with fully released artifacts—weights, full training data, code/recipes, logs, and thousands of intermediate checkpoints. It details an improved architecture and recipe focused on training stability and per-token efficiency, introduces the Dolmino Mix 1124 data mix via late-stage curriculum training during annealing, and adopts Tülu 3 best practices with Reinforcement Learning with Verifiable Rewards (RLVR).

**Key contributions**:
- Fully open: weights, full data, code/recipes, logs, and thousands of checkpoints released.
- Improved architecture and recipe for better stability and per-token efficiency.
- Dolmino Mix 1124 data mix, introduced via late-stage curriculum (annealing) training.
- Tülu 3-based post-training with RLVR; base models on the performance/compute Pareto frontier, matching or beating Llama 3.1, Qwen 2.5, Gemma 2.

**Why it matters**: When most "open" releases share only weights, OLMo 2 sets the bar for fully transparent models, letting researchers inspect and reproduce the entire training pipeline.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability — OLMo 2 完整公開訓練流程與檢查點，是研究本地模型行為、做深度研究與 agent observability（理解模型為何如此回應）的最佳「白盒」素材。
- **同領域**：與 02 Qwen3、04 Gemma 3 同屬 2025 開源陣營，但 OLMo 2 主打「資料＋流程全透明」；其 RLVR 後訓練呼應 01 DeepSeek-R1、03 Kimi k1.5 的 RL 推理路線。
