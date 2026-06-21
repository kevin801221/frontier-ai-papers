# Qwen3 Technical Report

> 領域：LLM ｜ arXiv [2505.09388](https://arxiv.org/abs/2505.09388) ｜ 發表 2025-05-14 ｜ [PDF](https://arxiv.org/pdf/2505.09388)

| 項目 | 內容 |
|------|------|
| 標題 | Qwen3 Technical Report |
| 作者 | An Yang, Anfeng Li, Baosong Yang, et al. |
| 發表 | 2025-05-14（arXiv 2505.09388） |
| 領域 | LLM（大語言模型） |
| 一句話定位 | 2025-05｜阿里開源旗艦，thinking/non-thinking 雙模式 |
| 連結 | [Abstract](https://arxiv.org/abs/2505.09388) ・ [PDF](https://arxiv.org/pdf/2505.09388) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：過去使用者常需在「聊天最佳化模型」與「專用推理模型」之間切換不同模型，造成部署與使用上的不便；同時開源模型在效能、效率與多語言能力上仍有提升空間。

**方法**：Qwen3 提供 dense 與 Mixture-of-Expert（MoE）兩種架構，參數規模從 0.6B 到 235B。關鍵創新是把「思考模式」（複雜多步推理）與「非思考模式」（快速、依情境回應）整合進統一框架，可依使用者查詢或對話模板動態切換；並導入「思考預算」（thinking budget）機制，讓使用者在推理時自適應分配運算資源，平衡延遲與效能。

**關鍵貢獻**：
- 將 thinking / non-thinking 雙模式整合進單一模型，免去在不同模型間切換。
- 提出 thinking budget 機制，依任務複雜度自適應分配推理算力。
- 透過旗艦模型的知識遷移，大幅降低建構小模型所需的運算資源。
- 多語言支援從 Qwen2.5 的 29 種擴展到 119 種語言與方言，並全系列以 Apache 2.0 開源。

**為什麼重要**：Qwen3 是 2025 年具代表性的開源旗艦，雙模式與思考預算讓單一模型同時兼顧速度與推理深度，並以寬鬆授權與廣泛多語言支援推動社群研究與全球可及性。

## 🇬🇧 English Summary

**Problem**: Users often had to switch between chat-optimized and dedicated reasoning models, and open models still had room to improve in performance, efficiency, and multilingual coverage.

**Approach**: Qwen3 spans dense and MoE architectures from 0.6B to 235B parameters. Its key innovation unifies a thinking mode (complex, multi-step reasoning) and a non-thinking mode (rapid responses) in one framework with dynamic switching, plus a thinking budget mechanism for adaptive inference-time compute allocation.

**Key contributions**:
- Unifies thinking and non-thinking modes into a single model, removing model-switching.
- Introduces a thinking budget to balance latency and performance by task complexity.
- Leverages flagship-model knowledge to cut compute needed for smaller models.
- Expands multilingual support from 29 to 119 languages/dialects; releases all models under Apache 2.0.

**Why it matters**: Qwen3 is a flagship 2025 open release whose dual-mode design and permissive licensing make a single model serve both fast and deep-reasoning needs, advancing community research and global accessibility.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：05 本地跑 GLM、10 本地深度研究、15 AI agent observability — Qwen3 全系列開源且涵蓋小到大尺寸，是本地部署與深度研究 agent 的常見骨幹；雙模式設計直接影響 agent 在「快回應」與「深推理」間的調度。
- **同領域**：thinking 模式延續 01 DeepSeek-R1、03 Kimi k1.5 的推理路線；作為開源旗艦，與 04 Gemma 3、05 OLMo 2 同屬 2025 開源模型陣營，但在 MoE 與雙模式整合上各有側重。
