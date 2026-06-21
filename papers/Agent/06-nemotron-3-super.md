# Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning

> 領域：Agent / Agentic AI（AI 智能體） ｜ arXiv [2604.12374](https://arxiv.org/abs/2604.12374) ｜ 發表 2026-04-14 ｜ [PDF](https://arxiv.org/pdf/2604.12374)

| 項目 | 內容 |
|------|------|
| 標題 | Nemotron 3 Super: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning |
| 作者 | NVIDIA, Aakshita Chandiramani, Aaron Blakeman, et al. |
| 發表 | 2026-04-14（arXiv 2604.12374） |
| 領域 | Agent / Agentic AI（AI 智能體） |
| 一句話定位 | 2026-04｜NVIDIA Nemotron 3 Super，MoE hybrid Mamba-Transformer，專為 agentic reasoning |
| 連結 | [Abstract](https://arxiv.org/abs/2604.12374) ・ [PDF](https://arxiv.org/pdf/2604.12374) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：如何打造一個面向 agentic reasoning、兼顧準確率與推理效率的開源大模型？目標是在維持常見 benchmark 競爭力的同時，大幅提升推理吞吐並支援超長上下文。

**方法**：Nemotron 3 Super 是 1200 億參數（啟用 120 億）的 hybrid Mamba-Attention Mixture-of-Experts（MoE）模型。它是 Nemotron 3 家族中首個：(1) 以 NVFP4 進行預訓練；(2) 採用 LatentMoE 這種同時優化「每 FLOP 準確率」與「每參數準確率」的新 MoE 架構；(3) 內含 MTP 層，透過原生 speculative decoding 加速推理。模型在 25 兆 tokens 上預訓練，再經 SFT 與 RL 後訓練。

**關鍵貢獻**：
- 提出 hybrid Mamba-Attention MoE 架構，專為 agentic reasoning 設計。
- 首度以 NVFP4 預訓練，並導入 LatentMoE 與 MTP 層（原生 speculative decoding）。
- 支援至多 1M context length，常見 benchmark 準確率相當，但推理吞吐較 GPT-OSS-120B 高達 2.2 倍、較 Qwen3.5-122B 高達 7.5 倍。
- 將資料集與 base／post-trained／量化 checkpoints 全數在 HuggingFace 開源。

**為什麼重要**：對需要長程、多步推理的 AI agent 而言，推理成本與吞吐是落地關鍵。Nemotron 3 Super 以開源、高效的 hybrid 架構，把 agentic reasoning 的部署門檻往下拉。

## 🇬🇧 English Summary

**Problem**: How to build an open model for agentic reasoning that balances accuracy with inference efficiency—keeping benchmark competitiveness while greatly increasing throughput and supporting very long context.

**Approach**: Nemotron 3 Super is a 120B-parameter (12B active) hybrid Mamba-Attention Mixture-of-Experts model. It is the first in the family to (1) pre-train in NVFP4, (2) use LatentMoE, a new MoE architecture optimizing accuracy per FLOP and per parameter, and (3) include MTP layers for native speculative decoding. It is pre-trained on 25T tokens, then post-trained with SFT and RL.

**Key contributions**:
- A hybrid Mamba-Attention MoE architecture for agentic reasoning.
- First NVFP4 pre-training, plus LatentMoE and MTP layers (native speculative decoding).
- Up to 1M context length with comparable benchmark accuracy, yet up to 2.2x and 7.5x higher inference throughput than GPT-OSS-120B and Qwen3.5-122B.
- Datasets and base/post-trained/quantized checkpoints open-sourced on HuggingFace.

**Why it matters**: For agents doing long-horizon, multi-step reasoning, throughput and cost are decisive. This open, efficient hybrid model lowers the barrier to deploying agentic reasoning.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：01 Trellis、04 LlamaIndex、07 Self-Learning Agents、11 AG-UI、15 debugging agents。
- **同領域**：07 Mamba-3（共用 SSM/Mamba 架構血統）；06 GLM-5（同樣面向 agentic、含 RL 後訓練）。
