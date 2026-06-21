# OpenVLA: An Open-Source Vision-Language-Action Model

> 領域：VLA（視覺語言動作模型）｜ arXiv [2406.09246](https://arxiv.org/abs/2406.09246) ｜ 發表 2024-06-13 ｜ [PDF](https://arxiv.org/pdf/2406.09246)

| 項目 | 內容 |
|------|------|
| 標題 | OpenVLA: An Open-Source Vision-Language-Action Model |
| 作者 | Moo Jin Kim, Karl Pertsch, Siddharth Karamcheti, et al. |
| 發表 | 2024-06-13（arXiv 2406.09246） |
| 領域 | VLA（Vision-Language-Action，具身智慧/機器人） |
| 一句話定位 | 2024-06｜開源 VLA 奠基，7B 機器人策略 |
| 連結 | [Abstract](https://arxiv.org/abs/2406.09246) ・ [PDF](https://arxiv.org/pdf/2406.09246) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：所謂 VLA 模型，就是把「相機看到的畫面 + 人類的語言指令」直接映射成「機器人該做的動作」的模型。要讓機器人不必每個新技能都從零訓練，可以像微調語言模型一樣微調 VLA 取得通用策略。然而過去多數 VLA 是封閉、不公開的，且缺乏高效微調到新任務的方法，阻礙了實際採用。

**方法**：OpenVLA 是一個 70 億參數的開源 VLA，建構在 Llama 2 語言模型上，並結合融合 DINOv2 與 SigLIP 預訓練特徵的視覺編碼器。它在 97 萬筆真實世界機器人示範資料（Open X-Embodiment）上訓練，學會把視覺與語言輸入轉成機器人動作。

**關鍵貢獻**：
- 提出 7B 參數的全開源通用操作 VLA，公開權重、微調 notebook 與 PyTorch 訓練程式碼。
- 在 29 個任務、多種機器人本體上，以絕對成功率高出封閉模型 RT-2-X（55B）16.5%，且參數量少 7 倍。
- 微調後在多物件、強語言定位的多任務環境表現優異，較 Diffusion Policy 等從零模仿學習法高 20.4%。
- 證實可用低秩適配（LoRA）在消費級 GPU 上微調，並透過量化高效部署而不損成功率。

**為什麼重要**：OpenVLA 把高效能 VLA 從封閉實驗室帶入開源社群，讓學術界與一般開發者也能在自有 GPU 上微調機器人策略，成為後續 VLA 研究的共同基線與起點。

## 🇬🇧 English Summary

**Problem**: VLA models map camera images plus language instructions directly into robot actions, letting robots be fine-tuned (like LLMs) into generalizable policies rather than trained from scratch. But most existing VLAs were closed and inaccessible, and prior work lacked efficient methods to fine-tune them for new tasks.

**Approach**: OpenVLA is a 7B-parameter open-source VLA built on a Llama 2 language model with a visual encoder fusing pretrained DINOv2 and SigLIP features, trained on 970k real-world robot demonstrations from Open X-Embodiment.

**Key contributions**:
- A fully open 7B generalist manipulation VLA with released checkpoints, fine-tuning notebooks, and PyTorch codebase.
- Outperforms the closed RT-2-X (55B) by 16.5% absolute task success across 29 tasks and multiple embodiments, with 7x fewer parameters.
- Strong fine-tuning generalization in multi-object, language-grounded multi-task settings, beating Diffusion Policy by 20.4%.
- Fine-tunable on consumer GPUs via low-rank adaptation and served efficiently via quantization without losing success rate.

**Why it matters**: OpenVLA brought high-performing VLAs into the open-source world, enabling researchers and developers to fine-tune robot policies on their own hardware, and became a common baseline for subsequent VLA work.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批 LinkedIn 文章無直接 VLA 論文，但 VLA 是當前具身智慧/機器人最前沿方向。OpenVLA 把「視覺+語言→動作」的端到端策略開源化，呼應 agent 與多模態趨勢——它本質上是「能動手的多模態 agent」，把語言模型的泛化能力延伸到物理世界。
- **同領域**：OpenVLA 是開源 VLA 的奠基里程碑，後續 π0（flow matching 連續動作）、π0.5（開放世界泛化）、GR00T N1（人形機器人雙系統）、SpatialVLA（空間表徵）都在其開創的方向上繼續演進。
