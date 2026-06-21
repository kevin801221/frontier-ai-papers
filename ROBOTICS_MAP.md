# 🦿 Robotics 學習地圖 · Roadmap to Robotics Agent

> 一條為「**轉職 Robotics / 具身智慧 Agent**」設計的論文學習路線 ｜ 涵蓋 **24 篇機器人論文 + 9 篇 VLA**(含 `papers/VLA/`) ｜ 更新 2026-06-21
> 從**操作基礎 → VLA 核心 → 子領域 → 前沿整合**,每篇都有繁中+英文重點。回到 [README](README.md) ｜ 全領域圖譜 [MAP.md](MAP.md)

## 🧭 學習路徑(4 階段)

```mermaid
graph TD
    S1["1️⃣ 打底<br/>操作 + 資料基礎"] --> S2["2️⃣ VLA 核心<br/>感知語言 → 動作"]
    S2 --> S3["3️⃣ 子領域展開<br/>人形 / 世界模型 / 移動 / 觸覺"]
    S3 --> S4["4️⃣ 前沿整合<br/>Robotics Agent"]
    S1 -.前置.- P0["LLM · RL · Transformer 基礎<br/>(見 papers/LLM, papers/RL-PostTraining)"]
```

### 1️⃣ 打底 — 操作範式與資料基礎

先懂機器人怎麼「學動作」與「資料從哪來」,這是一切的地基。

- [Diffusion Policy](papers/Robotics/Manipulation/01-diffusion-policy.md)
- [Universal Manipulation Interface](papers/Robotics/Manipulation/02-universal-manipulation-interface.md)
- [Open X-Embodiment](papers/Robotics/Sim2Real-Data/01-open-x-embodiment.md)
- [DROID](papers/Robotics/Sim2Real-Data/02-droid.md)

### 2️⃣ VLA 核心 — 把感知與語言變成動作

VLA 是當前具身智慧主線,從開源起點讀到業界旗艦。

- [OpenVLA](papers/VLA/01-openvla.md)
- Vision-Language-Action Flow
- Open-World
- [Gemini Robotics](papers/Robotics/VLA/01-gemini-robotics.md)
- [GR00T N1](papers/VLA/04-gr00t-n1.md)
- [SpatialVLA](papers/VLA/05-spatialvla.md)

### 3️⃣ 子領域展開 — 補齊四大支線

依興趣深入:人形全身控制、世界模型、腿足移動、靈巧觸覺。

- [HumanPlus](papers/Robotics/Humanoid/03-humanplus.md)
- [HOVER](papers/Robotics/Humanoid/02-hover.md)
- [ASAP](papers/Robotics/Humanoid/01-asap.md)
- [V-JEPA 2](papers/Robotics/World-Models/02-v-jepa-2.md)
- [Cosmos World Foundation Model Platform for Physical AI](papers/Robotics/World-Models/01-cosmos-world-foundation-model-platform-for-physical-ai.md)
- [Extreme Parkour with Legged Robots](papers/Robotics/Locomotion-Navigation/01-extreme-parkour-with-legged-robots.md)
- [ViNT](papers/Robotics/Locomotion-Navigation/02-vint.md)
- [Dream-Tac](papers/Robotics/Dexterous-Tactile/01-dream-tac.md)

### 4️⃣ 前沿整合 — 邁向 Robotics Agent

把 VLA、世界模型、agent 整合成能自主規劃行動的具身智能體。

- [InternVLA-A1](papers/VLA/06-internvla-a1.md)
- [World Action Models are Zero-shot Policies](papers/Robotics/VLA/02-world-action-models-are-zero-shot-policies.md)
- [Kairos](papers/Robotics/World-Models/03-kairos.md)
- [Xiaomi-Robotics-0](papers/VLA/07-xiaomi-robotics-0.md)
- [DexSim2Real](papers/Robotics/Dexterous-Tactile/03-dexsim2real.md)

> 💡 **前置基礎**:若 Transformer / RL / RLHF 還不熟,先讀 [`papers/LLM/`](papers/LLM/) 與 [`papers/RL-PostTraining/`](papers/RL-PostTraining/)(尤其 GRPO、Agentic RL 綜述)。

## 📚 7 子領域 × 全部論文

### 🦾 VLA — 視覺語言動作(共 9 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [OpenVLA](papers/VLA/01-openvla.md) | 2024-06-13 | 開源 VLA 奠基，7B 機器人策略 |
| [π_0](papers/VLA/02-pi-0.md) | 2024-10-31 | π0，flow matching 連續動作 |
| [π_0.5](papers/VLA/03-pi-0-5.md) | 2025-04-22 | π0.5，開放世界泛化 |
| [GR00T N1](papers/VLA/04-gr00t-n1.md) | 2025-03-18 | NVIDIA 通用人形機器人基礎模型 |
| [SpatialVLA](papers/VLA/05-spatialvla.md) | 2025-01-27 | 引入空間表徵的 VLA |
| [InternVLA-A1](papers/VLA/06-internvla-a1.md) | 2026-01-05 | InternVLA-A1，統一理解+生成+動作的 VLA |
| [Xiaomi-Robotics-0](papers/VLA/07-xiaomi-robotics-0.md) | 2026-02-13 | 小米開源高效 VLA（Xiaomi-Robotics-0） |
| [Gemini Robotics](papers/Robotics/VLA/01-gemini-robotics.md) | 2025-03-25 | DeepMind 把 Gemini 帶入物理世界的 VLA 旗艦 |
| [World Action Models are Zero-shot Policies](papers/Robotics/VLA/02-world-action-models-are-zero-shot-policies.md) | 2026-02-17 | world action model 當零樣本策略,補 VLA 物理 |

### 🧍 人形機器人 — Humanoid(4 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [ASAP](papers/Robotics/Humanoid/01-asap.md) | 2025-02-03 | 對齊模擬與真實物理,學敏捷人形全身技能(CMU×NVIDIA) |
| [HOVER](papers/Robotics/Humanoid/02-hover.md) | 2024-10-28 | NVIDIA 多功能神經全身控制器,統一多種人形控制模式 |
| [HumanPlus](papers/Robotics/Humanoid/03-humanplus.md) | 2024-06-15 | 從人類影片做人形 shadowing 與模仿學習(Stanford) |
| [Scalable and General Whole-Body Control for Cross-Humanoid Locomotion](papers/Robotics/Humanoid/04-scalable-and-general-whole-body-control-for-cross-humanoid-locomotion.md) | 2026-02-05 | 跨本體通用人形全身控制框架(XHugWBC) |

### 🤲 操作與抓取 — Manipulation(4 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [Diffusion Policy](papers/Robotics/Manipulation/01-diffusion-policy.md) | 2023-03-07 | 用動作擴散做視覺運動策略,操作學習奠基(必讀) |
| [Universal Manipulation Interface](papers/Robotics/Manipulation/02-universal-manipulation-interface.md) | 2024-02-15 | 手持夾爪野外採資料、免機器人教學的通用介面 UMI(必讀) |
| [DECO](papers/Robotics/Manipulation/03-deco.md) | 2026-02-05 | 雙手操作的解耦多模態擴散 Transformer(DECO) |
| [GR-Dexter Technical Report](papers/Robotics/Manipulation/04-gr-dexter-technical-report.md) | 2025-12-30 | 雙手靈巧手 VLA 的軟硬體資料整合框架(GR-Dexter) |

### 🐕 移動與導航 — Locomotion-Navigation(3 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [Extreme Parkour with Legged Robots](papers/Robotics/Locomotion-Navigation/01-extreme-parkour-with-legged-robots.md) | 2023-09-25 | 腿足機器人極限跑酷,端到端視覺運動(必讀) |
| [ViNT](papers/Robotics/Locomotion-Navigation/02-vint.md) | 2023-06-26 | 視覺導航基礎模型,跨機器人泛化(必讀) |
| [TRANS](papers/Robotics/Locomotion-Navigation/03-trans.md) | 2026-02-13 | 地形感知 RL 的敏捷導航(TRANS) |

### 🌐 世界模型 — World-Models(4 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [Cosmos World Foundation Model Platform for Physical AI](papers/Robotics/World-Models/01-cosmos-world-foundation-model-platform-for-physical-ai.md) | 2025-01-07 | NVIDIA 物理 AI 世界基礎模型平台(Cosmos) |
| [V-JEPA 2](papers/Robotics/World-Models/02-v-jepa-2.md) | 2025-06-11 | Meta 自監督影片世界模型,理解/預測/規劃(V-JEPA 2) |
| [Kairos](papers/Robotics/World-Models/03-kairos.md) | 2026-06-15 | 為 Physical AI 打造的原生世界模型堆疊(Kairos) |
| [World Model for Robot Learning](papers/Robotics/World-Models/04-world-model-for-robot-learning.md) | 2026-04-30 | 機器人世界模型完整綜述 |

### 📊 模擬遷移與資料 — Sim2Real-Data(4 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [Open X-Embodiment](papers/Robotics/Sim2Real-Data/01-open-x-embodiment.md) | 2023-10-13 | 跨機構大規模機器人資料集與 RT-X 模型(必讀) |
| [DROID](papers/Robotics/Sim2Real-Data/02-droid.md) | 2024-03-19 | 野外大規模機器人操作資料集(DROID) |
| [AgiBot World Colosseo](papers/Robotics/Sim2Real-Data/03-agibot-world-colosseo.md) | 2025-03-09 | 智元 AgiBot 大規模操作資料平台 |
| [Genie Sim 3.0](papers/Robotics/Sim2Real-Data/04-genie-sim-3-0.md) | 2026-01-05 | 高擬真綜合機器人學習模擬平台(Genie Sim 3.0) |

### 🖐️ 靈巧手與觸覺 — Dexterous-Tactile(3 篇)

| 論文 | 發表 | 定位 |
|------|:----:|------|
| [Dream-Tac](papers/Robotics/Dexterous-Tactile/01-dream-tac.md) | 2026-06-07 | 統一觸覺 world action model,接觸密集操作(Dre |
| [RealDexUMI](papers/Robotics/Dexterous-Tactile/02-realdexumi.md) | 2026-06-04 | 整合觸覺的穿戴式通用操作介面(RealDexUMI) |
| [DexSim2Real](papers/Robotics/Dexterous-Tactile/03-dexsim2real.md) | 2026-05-03 | foundation model 引導的靈巧操作 sim2real( |

## 🛠️ 技能樹(論文之外的實務)

轉 Robotics Agent 除了讀論文,動手能力同樣關鍵:

- **數學/ML 基礎**:深度學習、Transformer、強化學習(PPO/GRPO)、imitation learning、diffusion models
- **模擬器**:Isaac Lab / Isaac Sim、MuJoCo、Genesis、Genie Sim
- **框架工具**:ROS 2、[LeRobot](https://github.com/huggingface/lerobot)、PyTorch
- **核心方法**:diffusion policy、flow matching、sim-to-real、VLA 微調
- **硬體概念**:機械臂、夾爪/靈巧手、深度相機、觸覺感測
- **動手實作**:跑通 OpenVLA / LeRobot、在模擬器復現一個 policy、微調一個 VLA

## 🤝 一起補完這份地圖

這份清單一定有遺漏 —— 如果你有「**轉 Robotics 必讀**」的論文,歡迎到 [GitHub repo](https://github.com/kevin801221/frontier-ai-papers) 開 issue / PR,或在 LinkedIn 留言。每週持續更新中 ⭐
