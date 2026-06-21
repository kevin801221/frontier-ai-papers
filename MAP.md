# 🧭 知識圖譜與技術分類 MAP

> AI 技術領域知識圖譜 ｜ **68 篇 2025+ 必讀論文**(arXiv 實抓,雙語):核心 44 篇 + **Robotics 24 篇** ｜ 更新 2026-06-21

## 一、領域關係總圖
```mermaid
graph TD
    ML["機器學習 ML"] --> DL["深度學習 DL"]
    DL --> LLM["🧠 LLM"]
    DL --> CV["📷 CV"]
    DL --> MM["多模態 Multimodal"]
    LLM --> RL["🎯 RL / 後訓練"]
    LLM --> AG["🤖 Agent"]
    MM --> VLM["👁️ VLM"]
    VLM --> VLA["🦾 VLA"]
    CV --> VLA
    VLA --> ROB["🦿 Robotics<br/>(7 子領域)"]
    AG --> ROB
```

> 🦿 **Robotics** 另有完整學習地圖 → **[ROBOTICS_MAP.md](ROBOTICS_MAP.md)**(4 階段路徑、7 子領域 24 篇)

## 二、領域 × 代表論文
```mermaid
graph LR
    subgraph LLM["🧠 大語言模型 LLM"]
        LLM_1["DeepSeek-R1"]
        LLM_2["Qwen3 Technical Report"]
        LLM_3["Kimi k1.5"]
        LLM_4["Gemma 3 Technical Report"]
        LLM_5["2 OLMo 2 Furious"]
        LLM_6["GLM-5"]
        LLM_7["Mamba-3"]
    end
    subgraph RL_PostTraining["🎯 強化學習與後訓練 RL-PostTraining"]
        RL_PostTraining_1["DeepSeekMath"]
        RL_PostTraining_2["DAPO"]
        RL_PostTraining_3["Understanding R1-Zero-Li"]
        RL_PostTraining_4["VAPO"]
        RL_PostTraining_5["Tulu 3"]
        RL_PostTraining_6["The Landscape of Agentic"]
    end
    subgraph Agent["🤖 智能體 Agent"]
        Agent_1["ReAct"]
        Agent_2["AutoGen"]
        Agent_3["OpenHands"]
        Agent_4["Search-R1"]
        Agent_5["SWE-bench"]
        Agent_6["Nemotron 3 Super"]
    end
    subgraph VLM["👁️ 視覺語言模型 VLM"]
        VLM_1["Qwen2.5-VL Technical Rep"]
        VLM_2["InternVL3"]
        VLM_3["Kimi-VL Technical Report"]
        VLM_4["SmolVLM"]
        VLM_5["Molmo and PixMo"]
        VLM_6["Molmo2"]
    end
    subgraph VLA["🦾 視覺語言動作 VLA"]
        VLA_1["OpenVLA"]
        VLA_2["π_0"]
        VLA_3["π_0.5"]
        VLA_4["GR00T N1"]
        VLA_5["SpatialVLA"]
        VLA_6["InternVLA-A1"]
        VLA_7["Xiaomi-Robotics-0"]
    end
    subgraph CV["📷 電腦視覺 CV"]
        CV_1["SAM 2"]
        CV_2["VGGT"]
        CV_3["DINOv3"]
        CV_4["Depth Pro"]
        CV_5["RF-DETR"]
        CV_6["SAM 3D"]
    end
    subgraph Multimodal_Diffusion["🎨 多模態與擴散 Multimodal-Diffusion"]
        Multimodal_Diffusion_1["Janus-Pro"]
        Multimodal_Diffusion_2["Emerging Properties in U"]
        Multimodal_Diffusion_3["Lumina-Image 2.0"]
        Multimodal_Diffusion_4["Emu3"]
        Multimodal_Diffusion_5["Show-o"]
        Multimodal_Diffusion_6["Omni-Diffusion"]
    end
    subgraph ROBOT["🦿 Robotics (見 ROBOTICS_MAP.md)"]
        R_VLA["🦾 VLA"]
        R_Humanoid["🧍 Humanoid"]
        R_Manipulation["🤲 Manipulation"]
        R_Locomotion_Navigation["🐕 Locomotion/Nav"]
        R_World_Models["🌐 World Models"]
        R_Sim2Real_Data["📊 Sim2Real/Data"]
        R_Dexterous_Tactile["🖐️ Dexterous/Tactile"]
    end
```

## 三、領域總覽

| 領域 | 中文 | 範疇 | 論文數 |
|------|------|------|:----:|
| 🧠 **[LLM](papers/LLM/)** | 大語言模型 Large Language Models | 基礎模型、推理、本地部署 | 7 |
| 🎯 **[RL-PostTraining](papers/RL-PostTraining/)** | 強化學習與後訓練 RL & Post-training | RLHF / DPO / GRPO / RLVR / Agentic RL | 6 |
| 🤖 **[Agent](papers/Agent/)** | 智能體 Agentic AI | 規劃、工具使用、多智能體、coding agent | 6 |
| 👁️ **[VLM](papers/VLM/)** | 視覺語言模型 Vision-Language Models | 圖文理解、文件、影片、grounding | 6 |
| 🦾 **[VLA](papers/VLA/)** | 視覺語言動作 Vision-Language-Action | 具身智慧 / 機器人基礎模型 | 7 |
| 📷 **[CV](papers/CV/)** | 電腦視覺 Computer Vision | 分割、偵測、深度、3D 重建 | 6 |
| 🎨 **[Multimodal-Diffusion](papers/Multimodal-Diffusion/)** | 多模態與擴散 Multimodal & Diffusion | 統一理解生成、文生圖 | 6 |
| 🦿 **[Robotics](ROBOTICS_MAP.md)** | 機器人 / 具身智慧 | VLA·人形·操作·移動·世界模型·Sim2Real·觸覺 | 24 |

## 四、各領域論文

### 🧠 LLM — 大語言模型（Large Language Models）

*基礎模型、推理、本地部署*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [DeepSeek-R1](papers/LLM/01-deepseek-r1.md) | 2025-01-22 | 以純 RL 激發推理能力，開創 reasoning model 浪潮 |
| 2 | [Qwen3 Technical Report](papers/LLM/02-qwen3-technical-report.md) | 2025-05-14 | 阿里開源旗艦，thinking/non-thinking 雙模式 |
| 3 | [Kimi k1.5](papers/LLM/03-kimi-k1-5.md) | 2025-01-22 | 長思維鏈 RL 擴展，對標 o1 |
| 4 | [Gemma 3 Technical Report](papers/LLM/04-gemma-3-technical-report.md) | 2025-03-25 | Google 開源多模態小模型 |
| 5 | [2 OLMo 2 Furious](papers/LLM/05-2-olmo-2-furious.md) | 2024-12-31 | 全開放(資料+權重+流程)語言模型代表 |
| 6 | [GLM-5](papers/LLM/06-glm-5.md) | 2026-02-17 | 智譜 GLM-5，從 vibe coding 邁向 agentic  |
| 7 | [Mamba-3](papers/LLM/07-mamba-3.md) | 2026-03-16 | Mamba-3，新一代狀態空間模型(SSM)序列建模 |

### 🎯 RL-PostTraining — 強化學習與後訓練（RL & Post-training）

*RLHF / DPO / GRPO / RLVR / Agentic RL*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [DeepSeekMath](papers/RL-PostTraining/01-deepseekmath.md) | 2024-02-05 | GRPO 演算法奠基之作(必讀) |
| 2 | [DAPO](papers/RL-PostTraining/02-dapo.md) | 2025-03-18 | 開源大規模 LLM RL 系統與技巧 |
| 3 | [Understanding R1-Zero-Li](papers/RL-PostTraining/03-understanding-r1-zero-like-training.md) | 2025-03-26 | 批判性解析 R1-Zero 訓練(Dr. GRPO) |
| 4 | [VAPO](papers/RL-PostTraining/04-vapo.md) | 2025-04-07 | value-based RL 用於長推理 |
| 5 | [Tulu 3](papers/RL-PostTraining/05-tulu-3.md) | 2024-11-22 | 開放後訓練完整配方(SFT+DPO+RLVR) |
| 6 | [The Landscape of Agentic](papers/RL-PostTraining/06-the-landscape-of-agentic-reinforcement-learning-for-llms.md) | 2025-09-02 | Agentic RL 範式綜述：從 reasoning RL 邁向自 |

### 🤖 Agent — 智能體（Agentic AI）

*規劃、工具使用、多智能體、coding agent*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [ReAct](papers/Agent/01-react.md) | 2022-10-06 | 推理+行動交織，agent 範式奠基(必讀) |
| 2 | [AutoGen](papers/Agent/02-autogen.md) | 2023-08-16 | 多智能體對話框架奠基 |
| 3 | [OpenHands](papers/Agent/03-openhands.md) | 2024-07-23 | 開源 coding agent 平台 |
| 4 | [Search-R1](papers/Agent/04-search-r1.md) | 2025-03-12 | 以 RL 訓練 LLM 自主檢索的 agent |
| 5 | [SWE-bench](papers/Agent/05-swe-bench.md) | 2023-10-10 | 真實 GitHub issue 的 agent 評測基準 |
| 6 | [Nemotron 3 Super](papers/Agent/06-nemotron-3-super.md) | 2026-04-14 | NVIDIA Nemotron 3 Super，MoE hybrid |

### 👁️ VLM — 視覺語言模型（Vision-Language Models）

*圖文理解、文件、影片、grounding*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [Qwen2.5-VL Technical Rep](papers/VLM/01-qwen2-5-vl-technical-report.md) | 2025-02-19 | 阿里視覺語言旗艦，文件/影片/grounding |
| 2 | [InternVL3](papers/VLM/02-internvl3.md) | 2025-04-14 | 原生多模態預訓練 + 測試期擴展 |
| 3 | [Kimi-VL Technical Report](papers/VLM/03-kimi-vl-technical-report.md) | 2025-04-10 | MoE 視覺語言模型，長上下文 |
| 4 | [SmolVLM](papers/VLM/04-smolvlm.md) | 2025-04-07 | 小型高效多模態，端側可跑 |
| 5 | [Molmo and PixMo](papers/VLM/05-molmo-and-pixmo.md) | 2024-09-25 | 全開放權重與資料的 VLM 代表 |
| 6 | [Molmo2](papers/VLM/06-molmo2.md) | 2026-01-15 | Molmo2，加入影片理解與 grounding 的全開放 VLM（ |

### 🦾 VLA — 視覺語言動作（Vision-Language-Action）

*具身智慧 / 機器人基礎模型*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [OpenVLA](papers/VLA/01-openvla.md) | 2024-06-13 | 開源 VLA 奠基，7B 機器人策略 |
| 2 | [π_0](papers/VLA/02-pi-0.md) | 2024-10-31 | π0，flow matching 連續動作 |
| 3 | [π_0.5](papers/VLA/03-pi-0-5.md) | 2025-04-22 | π0.5，開放世界泛化 |
| 4 | [GR00T N1](papers/VLA/04-gr00t-n1.md) | 2025-03-18 | NVIDIA 通用人形機器人基礎模型 |
| 5 | [SpatialVLA](papers/VLA/05-spatialvla.md) | 2025-01-27 | 引入空間表徵的 VLA |
| 6 | [InternVLA-A1](papers/VLA/06-internvla-a1.md) | 2026-01-05 | InternVLA-A1，統一理解+生成+動作的 VLA |
| 7 | [Xiaomi-Robotics-0](papers/VLA/07-xiaomi-robotics-0.md) | 2026-02-13 | 小米開源高效 VLA（Xiaomi-Robotics-0） |

### 📷 CV — 電腦視覺（Computer Vision）

*分割、偵測、深度、3D 重建*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [SAM 2](papers/CV/01-sam-2.md) | 2024-08-01 | 影像+影片統一分割(必讀) |
| 2 | [VGGT](papers/CV/02-vggt.md) | 2025-03-14 | CVPR 2025 best paper，前饋 3D 重建 |
| 3 | [DINOv3](papers/CV/03-dinov3.md) | 2025-08-13 | 自監督視覺特徵新標竿 |
| 4 | [Depth Pro](papers/CV/04-depth-pro.md) | 2024-10-02 | 秒級單目 metric 深度 |
| 5 | [RF-DETR](papers/CV/05-rf-detr.md) | 2025-11-12 | NAS 即時偵測 Transformer(對應文章12) |
| 6 | [SAM 3D](papers/CV/06-sam-3d.md) | 2025-11-20 | SAM 3D，從單張影像 3D 化任意物件（CVPR 2026 to |

### 🎨 Multimodal-Diffusion — 多模態與擴散（Multimodal & Diffusion）

*統一理解生成、文生圖*

| # | 論文 | 發表 | 定位 |
|:-:|------|:----:|------|
| 1 | [Janus-Pro](papers/Multimodal-Diffusion/01-janus-pro.md) | 2025-01-29 | 解耦視覺編碼的統一理解+生成 |
| 2 | [Emerging Properties in U](papers/Multimodal-Diffusion/02-emerging-properties-in-unified-multimodal-pretraining.md) | 2025-05-20 | BAGEL，統一多模態預訓練湧現能力 |
| 3 | [Lumina-Image 2.0](papers/Multimodal-Diffusion/03-lumina-image-2-0.md) | 2025-03-27 | 統一高效文生圖 |
| 4 | [Emu3](papers/Multimodal-Diffusion/04-emu3.md) | 2024-09-27 | 純 next-token 統一多模態(奠基) |
| 5 | [Show-o](papers/Multimodal-Diffusion/05-show-o.md) | 2024-08-22 | 單一 Transformer 統一理解與生成 |
| 6 | [Omni-Diffusion](papers/Multimodal-Diffusion/06-omni-diffusion.md) | 2026-03-06 | Omni-Diffusion，統一理解+生成的擴散多模態模型 |

### 🦿 Robotics — 機器人 / 具身智慧(24 篇,7 子領域)

完整學習路徑見 **[ROBOTICS_MAP.md](ROBOTICS_MAP.md)**。子領域:

- **🦾 VLA** (2 篇) → [`papers/Robotics/VLA/`](papers/Robotics/VLA/)
- **🧍 Humanoid** (4 篇) → [`papers/Robotics/Humanoid/`](papers/Robotics/Humanoid/)
- **🤲 Manipulation** (4 篇) → [`papers/Robotics/Manipulation/`](papers/Robotics/Manipulation/)
- **🐕 Locomotion/Nav** (3 篇) → [`papers/Robotics/Locomotion-Navigation/`](papers/Robotics/Locomotion-Navigation/)
- **🌐 World Models** (4 篇) → [`papers/Robotics/World-Models/`](papers/Robotics/World-Models/)
- **📊 Sim2Real/Data** (4 篇) → [`papers/Robotics/Sim2Real-Data/`](papers/Robotics/Sim2Real-Data/)
- **🖐️ Dexterous/Tactile** (3 篇) → [`papers/Robotics/Dexterous-Tactile/`](papers/Robotics/Dexterous-Tactile/)
