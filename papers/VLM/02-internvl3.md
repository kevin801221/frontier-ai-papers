# InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models

> 領域：VLM（視覺語言模型）｜ arXiv [2504.10479](https://arxiv.org/abs/2504.10479) ｜ 發表 2025-04-14 ｜ [PDF](https://arxiv.org/pdf/2504.10479)

| 項目 | 內容 |
|------|------|
| 標題 | InternVL3: Exploring Advanced Training and Test-Time Recipes for Open-Source Multimodal Models |
| 作者 | Jinguo Zhu, Weiyun Wang, Zhe Chen, et al. |
| 發表 | 2025-04-14（arXiv 2504.10479） |
| 領域 | VLM（視覺語言模型 Vision-Language Model） |
| 一句話定位 | 2025-04｜原生多模態預訓練 + 測試期擴展 |
| 連結 | [Abstract](https://arxiv.org/abs/2504.10479) ・ [PDF](https://arxiv.org/pdf/2504.10479) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：傳統做法是先訓練純文字 LLM，再「事後」加裝視覺能力轉成多模態模型（MLLM），這會帶來複雜的對齊難題。能否在單一預訓練階段同時學會語言與多模態能力？

**方法**：InternVL3 採用原生多模態預訓練範式，在同一階段從多元多模態資料與純文字語料中聯合習得視覺與語言能力，避免事後拼接的對齊問題。它導入可變視覺位置編碼（V2PE）以支援更長的多模態上下文，後訓練採用 SFT 與混合偏好優化（MPO），並搭配測試期擴展（test-time scaling）策略與優化的訓練基礎設施。

**關鍵貢獻**：
- 原生多模態預訓練：單一階段聯合學習，解決傳統事後訓練的對齊複雜度。
- V2PE 可變視覺位置編碼，支援延伸的多模態長上下文。
- 後訓練結合 SFT + MPO，並引入測試期擴展策略。
- InternVL3-78B 在 MMMU 取得 72.2 分，創開源 MLLM 新標竿，並承諾開放訓練資料與權重。

**為什麼重要**：它證明「原生多模態」是比「文字模型事後加視覺」更乾淨的路線，且以全開放（資料＋權重）的方式逼近 ChatGPT-4o、Claude 3.5 Sonnet、Gemini 2.5 Pro 等專有模型。

## 🇬🇧 English Summary

**Problem**: The usual recipe adapts a text-only LLM into a multimodal model after the fact, creating alignment headaches. Can vision and language be learned jointly in a single pre-training stage?

**Approach**: InternVL3 adopts native multimodal pre-training, jointly acquiring multimodal and linguistic skills from diverse multimodal data and pure-text corpora in one stage. It adds variable visual position encoding (V2PE) for longer multimodal contexts, uses SFT plus mixed preference optimization (MPO) for post-training, and applies test-time scaling with optimized infrastructure.

**Key contributions**:
- Native multimodal pre-training that avoids post-hoc alignment complexity.
- V2PE for extended multimodal contexts.
- Post-training with SFT + MPO plus test-time scaling.
- InternVL3-78B scores 72.2 on MMMU, a new open-source SOTA; data and weights to be released.

**Why it matters**: It shows native multimodal training is a cleaner path than bolting vision onto a text model, while staying fully open and rivaling top proprietary models.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLM 論文，但與多模態 AI 趨勢相關。InternVL3 的「原生多模態預訓練」理念與「08 UniRL 多模態」的多模態統一訓練方向相呼應，其開放資料精神亦可與「04 LlamaIndex 多模態文件」的應用層串接。
- **同領域**：與本批 Qwen2.5-VL、Molmo 同為開源視覺語言旗艦；其全開放資料/權重路線與 Molmo（PixMo 資料集）的開放理念高度一致。
