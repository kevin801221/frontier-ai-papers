# Kimi-VL Technical Report

> 領域：VLM（視覺語言模型）｜ arXiv [2504.07491](https://arxiv.org/abs/2504.07491) ｜ 發表 2025-04-10 ｜ [PDF](https://arxiv.org/pdf/2504.07491)

| 項目 | 內容 |
|------|------|
| 標題 | Kimi-VL Technical Report |
| 作者 | Kimi Team, Angang Du, Bohong Yin, et al. |
| 發表 | 2025-04-10（arXiv 2504.07491） |
| 領域 | VLM（視覺語言模型 Vision-Language Model） |
| 一句話定位 | 2025-04｜MoE 視覺語言模型，長上下文 |
| 連結 | [Abstract](https://arxiv.org/abs/2504.07491) ・ [PDF](https://arxiv.org/pdf/2504.07491) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：如何打造一個同時具備強大多模態推理、長上下文理解與代理能力的視覺語言模型，又能維持低運算成本、適合實際部署？

**方法**：Kimi-VL 採用 Mixture-of-Experts（MoE）架構，語言解碼器只啟用 2.8B 參數（Kimi-VL-A3B），在效率與能力間取得平衡。它配備原生解析度視覺編碼器 MoonViT，可理解超高解析度輸入；並具 128K 延伸上下文視窗以處理長文件與長影片。團隊進一步以長思維鏈（long-CoT）的 SFT 加 RL，推出長思考變體 Kimi-VL-Thinking-2506，強化長程推理。

**關鍵貢獻**：
- 高效 MoE 設計：僅啟用 2.8B 參數即達到與旗艦模型相當的多模態表現。
- 強代理能力：在多輪代理任務（如 OSWorld）表現亮眼，多項領域勝過 GPT-4o。
- 長上下文：128K 視窗，於 LongVideoBench、MMLongBench-Doc 取得佳績。
- MoonViT 原生解析度編碼器處理超高解析度輸入；Thinking 變體強化 MMMU 等長程推理。

**為什麼重要**：它示範了 MoE 路線能在「小啟用參數」下達成大模型級的多模態與代理能力，並開源程式碼與模型，對端側與成本敏感場景特別有價值。

## 🇬🇧 English Summary

**Problem**: How to build a VLM with strong multimodal reasoning, long-context understanding, and agent skills while keeping inference cost low enough for real deployment?

**Approach**: Kimi-VL is an open-source Mixture-of-Experts VLM that activates only 2.8B parameters in its language decoder (Kimi-VL-A3B). Its native-resolution MoonViT encoder handles ultra-high-resolution inputs, and a 128K context window supports long documents and videos. A long-thinking variant, Kimi-VL-Thinking-2506, is trained via long-CoT SFT and RL for long-horizon reasoning.

**Key contributions**:
- Efficient MoE: flagship-level multimodal performance with only 2.8B activated parameters.
- Strong agent ability on multi-turn tasks (e.g., OSWorld), surpassing GPT-4o in several domains.
- Long-context with a 128K window, strong on LongVideoBench and MMLongBench-Doc.
- MoonViT native-resolution encoder; the Thinking variant boosts MMMU and other reasoning benchmarks.

**Why it matters**: It shows MoE can deliver large-model multimodal and agent capability at a small activated-parameter cost, with open code and weights—valuable for cost-sensitive and edge scenarios.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關。Kimi-VL 的長思維鏈推理與代理能力呼應「08 UniRL 多模態」的 RL 多模態主題；其長文件理解能力與「04 LlamaIndex 多模態文件」的文件智慧應用相通。
- **同領域**：與本批 Qwen2.5-VL、InternVL3 同屬 2025 開源視覺語言旗艦，Kimi-VL 以 MoE 高效率與長上下文為差異化特色。
