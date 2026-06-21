# 📚 必讀論文總表（44 篇）

> 7 大 AI 領域 ｜ metadata 由 **arXiv API 實抓**（真實標題/作者/日期/abstract/連結）｜ 每篇含**繁中 + 英文**雙語總結 ｜ 更新 2026-06-21

> **選文原則**：以 **2025 年後**最重要、最具代表性的論文為主；少數 2022–2024 奠基經典（ReAct、GRPO、SAM 2 等）標註保留以利理解脈絡。

> 🔎 **2026 上半年新作**（各領域 seq 06 起）由 **firecrawl + 網頁搜尋**從 Sebastian Raschka 2026 清單、CVPR 2026 精選、arXiv 等社群來源補強，克服模型知識截止的盲區。

📂 知識圖譜見 [MAP.md](../MAP.md)

---

## 🧠 LLM — 大語言模型 / Large Language Models

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[DeepSeek-R1](LLM/01-deepseek-r1.md)** | 2025-01-22 | [2501.12948](https://arxiv.org/abs/2501.12948) | 2025-01｜以純 RL 激發推理能力，開創 reasoning model 浪潮 |
| 2 | **[Qwen3 Technical Report](LLM/02-qwen3-technical-report.md)** | 2025-05-14 | [2505.09388](https://arxiv.org/abs/2505.09388) | 2025-05｜阿里開源旗艦，thinking/non-thinking 雙模式 |
| 3 | **[Kimi k1.5](LLM/03-kimi-k1-5.md)** | 2025-01-22 | [2501.12599](https://arxiv.org/abs/2501.12599) | 2025-01｜長思維鏈 RL 擴展，對標 o1 |
| 4 | **[Gemma 3 Technical Report](LLM/04-gemma-3-technical-report.md)** | 2025-03-25 | [2503.19786](https://arxiv.org/abs/2503.19786) | 2025-03｜Google 開源多模態小模型 |
| 5 | **[2 OLMo 2 Furious](LLM/05-2-olmo-2-furious.md)** | 2024-12-31 | [2501.00656](https://arxiv.org/abs/2501.00656) | 2024-12｜全開放(資料+權重+流程)語言模型代表 |
| 6 | **[GLM-5](LLM/06-glm-5.md)** | 2026-02-17 | [2602.15763](https://arxiv.org/abs/2602.15763) | 2026-02｜智譜 GLM-5，從 vibe coding 邁向 agentic engineering（呼應 Trellis） |
| 7 | **[Mamba-3](LLM/07-mamba-3.md)** | 2026-03-16 | [2603.15569](https://arxiv.org/abs/2603.15569) | 2026-03｜Mamba-3，新一代狀態空間模型(SSM)序列建模 |

## 🎯 RL-PostTraining — 強化學習與後訓練 / RL & Post-training

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[DeepSeekMath](RL-PostTraining/01-deepseekmath.md)** | 2024-02-05 | [2402.03300](https://arxiv.org/abs/2402.03300) | 2024-02｜GRPO 演算法奠基之作(必讀) |
| 2 | **[DAPO](RL-PostTraining/02-dapo.md)** | 2025-03-18 | [2503.14476](https://arxiv.org/abs/2503.14476) | 2025-03｜開源大規模 LLM RL 系統與技巧 |
| 3 | **[Understanding R1-Zero-Li](RL-PostTraining/03-understanding-r1-zero-like-training.md)** | 2025-03-26 | [2503.20783](https://arxiv.org/abs/2503.20783) | 2025-03｜批判性解析 R1-Zero 訓練(Dr. GRPO) |
| 4 | **[VAPO](RL-PostTraining/04-vapo.md)** | 2025-04-07 | [2504.05118](https://arxiv.org/abs/2504.05118) | 2025-04｜value-based RL 用於長推理 |
| 5 | **[Tulu 3](RL-PostTraining/05-tulu-3.md)** | 2024-11-22 | [2411.15124](https://arxiv.org/abs/2411.15124) | 2024-11｜開放後訓練完整配方(SFT+DPO+RLVR) |
| 6 | **[The Landscape of Agentic](RL-PostTraining/06-the-landscape-of-agentic-reinforcement-learning-for-llms.md)** | 2025-09-02 | [2509.02547](https://arxiv.org/abs/2509.02547) | 2025-09｜Agentic RL 範式綜述：從 reasoning RL 邁向自主 agent |

## 🤖 Agent — 智能體 / Agentic AI

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[ReAct](Agent/01-react.md)** | 2022-10-06 | [2210.03629](https://arxiv.org/abs/2210.03629) | 2022｜推理+行動交織，agent 範式奠基(必讀) |
| 2 | **[AutoGen](Agent/02-autogen.md)** | 2023-08-16 | [2308.08155](https://arxiv.org/abs/2308.08155) | 2023｜多智能體對話框架奠基 |
| 3 | **[OpenHands](Agent/03-openhands.md)** | 2024-07-23 | [2407.16741](https://arxiv.org/abs/2407.16741) | 2024｜開源 coding agent 平台 |
| 4 | **[Search-R1](Agent/04-search-r1.md)** | 2025-03-12 | [2503.09516](https://arxiv.org/abs/2503.09516) | 2025-03｜以 RL 訓練 LLM 自主檢索的 agent |
| 5 | **[SWE-bench](Agent/05-swe-bench.md)** | 2023-10-10 | [2310.06770](https://arxiv.org/abs/2310.06770) | 2023｜真實 GitHub issue 的 agent 評測基準 |
| 6 | **[Nemotron 3 Super](Agent/06-nemotron-3-super.md)** | 2026-04-14 | [2604.12374](https://arxiv.org/abs/2604.12374) | 2026-04｜NVIDIA Nemotron 3 Super，MoE hybrid Mamba-Transformer，專為 agentic reasoning |

## 👁️ VLM — 視覺語言模型 / Vision-Language Models

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[Qwen2.5-VL Technical Rep](VLM/01-qwen2-5-vl-technical-report.md)** | 2025-02-19 | [2502.13923](https://arxiv.org/abs/2502.13923) | 2025-02｜阿里視覺語言旗艦，文件/影片/grounding |
| 2 | **[InternVL3](VLM/02-internvl3.md)** | 2025-04-14 | [2504.10479](https://arxiv.org/abs/2504.10479) | 2025-04｜原生多模態預訓練 + 測試期擴展 |
| 3 | **[Kimi-VL Technical Report](VLM/03-kimi-vl-technical-report.md)** | 2025-04-10 | [2504.07491](https://arxiv.org/abs/2504.07491) | 2025-04｜MoE 視覺語言模型，長上下文 |
| 4 | **[SmolVLM](VLM/04-smolvlm.md)** | 2025-04-07 | [2504.05299](https://arxiv.org/abs/2504.05299) | 2025-04｜小型高效多模態，端側可跑 |
| 5 | **[Molmo and PixMo](VLM/05-molmo-and-pixmo.md)** | 2024-09-25 | [2409.17146](https://arxiv.org/abs/2409.17146) | 2024-09｜全開放權重與資料的 VLM 代表 |
| 6 | **[Molmo2](VLM/06-molmo2.md)** | 2026-01-15 | [2601.10611](https://arxiv.org/abs/2601.10611) | 2026-01｜Molmo2，加入影片理解與 grounding 的全開放 VLM（CVPR 2026） |

## 🦾 VLA — 視覺語言動作 / Vision-Language-Action

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[OpenVLA](VLA/01-openvla.md)** | 2024-06-13 | [2406.09246](https://arxiv.org/abs/2406.09246) | 2024-06｜開源 VLA 奠基，7B 機器人策略 |
| 2 | **[π_0](VLA/02-pi-0.md)** | 2024-10-31 | [2410.24164](https://arxiv.org/abs/2410.24164) | 2024-10｜π0，flow matching 連續動作 |
| 3 | **[π_0.5](VLA/03-pi-0-5.md)** | 2025-04-22 | [2504.16054](https://arxiv.org/abs/2504.16054) | 2025-04｜π0.5，開放世界泛化 |
| 4 | **[GR00T N1](VLA/04-gr00t-n1.md)** | 2025-03-18 | [2503.14734](https://arxiv.org/abs/2503.14734) | 2025-03｜NVIDIA 通用人形機器人基礎模型 |
| 5 | **[SpatialVLA](VLA/05-spatialvla.md)** | 2025-01-27 | [2501.15830](https://arxiv.org/abs/2501.15830) | 2025-01｜引入空間表徵的 VLA |
| 6 | **[InternVLA-A1](VLA/06-internvla-a1.md)** | 2026-01-05 | [2601.02456](https://arxiv.org/abs/2601.02456) | 2026-01｜InternVLA-A1，統一理解+生成+動作的 VLA |
| 7 | **[Xiaomi-Robotics-0](VLA/07-xiaomi-robotics-0.md)** | 2026-02-13 | [2602.12684](https://arxiv.org/abs/2602.12684) | 2026-02｜小米開源高效 VLA（Xiaomi-Robotics-0） |

## 📷 CV — 電腦視覺 / Computer Vision

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[SAM 2](CV/01-sam-2.md)** | 2024-08-01 | [2408.00714](https://arxiv.org/abs/2408.00714) | 2024-08｜影像+影片統一分割(必讀) |
| 2 | **[VGGT](CV/02-vggt.md)** | 2025-03-14 | [2503.11651](https://arxiv.org/abs/2503.11651) | 2025-03｜CVPR 2025 best paper，前饋 3D 重建 |
| 3 | **[DINOv3](CV/03-dinov3.md)** | 2025-08-13 | [2508.10104](https://arxiv.org/abs/2508.10104) | 2025-08｜自監督視覺特徵新標竿 |
| 4 | **[Depth Pro](CV/04-depth-pro.md)** | 2024-10-02 | [2410.02073](https://arxiv.org/abs/2410.02073) | 2024-10｜秒級單目 metric 深度 |
| 5 | **[RF-DETR](CV/05-rf-detr.md)** | 2025-11-12 | [2511.09554](https://arxiv.org/abs/2511.09554) | 2025-11｜NAS 即時偵測 Transformer(對應文章12) |
| 6 | **[SAM 3D](CV/06-sam-3d.md)** | 2025-11-20 | [2511.16624](https://arxiv.org/abs/2511.16624) | 2025-11｜SAM 3D，從單張影像 3D 化任意物件（CVPR 2026 top） |

## 🎨 Multimodal-Diffusion — 多模態與擴散 / Multimodal & Diffusion

| # | 論文 | 發表 | arXiv | 一句話定位 |
|:-:|------|:----:|:-----:|------|
| 1 | **[Janus-Pro](Multimodal-Diffusion/01-janus-pro.md)** | 2025-01-29 | [2501.17811](https://arxiv.org/abs/2501.17811) | 2025-01｜解耦視覺編碼的統一理解+生成 |
| 2 | **[Emerging Properties in U](Multimodal-Diffusion/02-emerging-properties-in-unified-multimodal-pretraining.md)** | 2025-05-20 | [2505.14683](https://arxiv.org/abs/2505.14683) | 2025-05｜BAGEL，統一多模態預訓練湧現能力 |
| 3 | **[Lumina-Image 2.0](Multimodal-Diffusion/03-lumina-image-2-0.md)** | 2025-03-27 | [2503.21758](https://arxiv.org/abs/2503.21758) | 2025-03｜統一高效文生圖 |
| 4 | **[Emu3](Multimodal-Diffusion/04-emu3.md)** | 2024-09-27 | [2409.18869](https://arxiv.org/abs/2409.18869) | 2024-09｜純 next-token 統一多模態(奠基) |
| 5 | **[Show-o](Multimodal-Diffusion/05-show-o.md)** | 2024-08-22 | [2408.12528](https://arxiv.org/abs/2408.12528) | 2024-08｜單一 Transformer 統一理解與生成 |
| 6 | **[Omni-Diffusion](Multimodal-Diffusion/06-omni-diffusion.md)** | 2026-03-06 | [2603.06577](https://arxiv.org/abs/2603.06577) | 2026-03｜Omni-Diffusion，統一理解+生成的擴散多模態模型 |

---

_所有論文連結指向 arXiv 官方頁面。每篇 md 含核心問題、方法、關鍵貢獻、為什麼重要（繁中＋英文）及與本專案文章的關聯。_