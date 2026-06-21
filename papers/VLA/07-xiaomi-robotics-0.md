# Xiaomi-Robotics-0: An Open-Sourced Vision-Language-Action Model with Real-Time Execution

> 領域：VLA（視覺語言動作模型） ｜ arXiv [2602.12684](https://arxiv.org/abs/2602.12684) ｜ 發表 2026-02-13 ｜ [PDF](https://arxiv.org/pdf/2602.12684)

| 項目 | 內容 |
|------|------|
| 標題 | Xiaomi-Robotics-0: An Open-Sourced Vision-Language-Action Model with Real-Time Execution |
| 作者 | Rui Cai, Jun Guo, Xinze He, et al. |
| 發表 | 2026-02-13（arXiv 2602.12684） |
| 領域 | VLA（視覺語言動作模型） |
| 一句話定位 | 2026-02｜小米開源高效 VLA（Xiaomi-Robotics-0） |
| 連結 | [Abstract](https://arxiv.org/abs/2602.12684) ・ [PDF](https://arxiv.org/pdf/2602.12684) |

---

## 🇹🇼 繁體中文總整理

> 先給非機器人讀者：VLA（視覺語言動作模型）就是把「看到的畫面 + 文字指令」直接轉成「機器人要執行的動作」。這篇的重點是讓這個轉換「夠快、夠順」，能在真實機器人上即時運行。

**核心問題**：VLA 模型在真實機器人上部署時，最大痛點是推論延遲——模型算動作的速度跟不上機器人連續執行的需求，導致動作卡頓、不連貫。如何在不犧牲泛化能力的前提下，做到快速且平滑的即時執行，是落地的關鍵。

**方法**：Xiaomi-Robotics-0 先在大規模跨形態（cross-embodiment）機器人軌跡與視覺語言資料上預訓練，賦予廣泛且可泛化的動作生成能力，同時避免遺忘底層 VLM 的視覺語意知識。後訓練階段提出多項針對「非同步執行」的訓練技術以對抗真機 rollout 的推論延遲；部署時則仔細對齊連續預測動作塊（action chunk）的時間步，確保連續無縫的即時 rollout。

**關鍵貢獻**：
- 跨形態預訓練 + 防止災難性遺忘，兼顧廣泛泛化與視覺語意知識。
- 提出非同步執行（asynchronous execution）的後訓練技術，直接對抗推論延遲。
- 部署時對齊連續動作塊時間步，達成連續、平滑的即時 rollout。
- 全部開源，且能在消費級 GPU 上快速順暢運行，在多項模擬基準達 SOTA，並在兩項雙臂精細操作真機任務上取得高成功率與吞吐量。

**為什麼重要**：它把「VLA 能不能在便宜硬體上即時跑」這個落地門檻往下拉，並且完全開源，對機器人開發者把 VLA 真正用到實機上極具參考價值。

## 🇬🇧 English Summary

> For non-roboticists: a VLA model turns visual input plus language instructions directly into robot actions; this work focuses on making that fast and smooth enough for real-time execution.

**Problem**: Deploying VLA models on real robots is bottlenecked by inference latency—the model can't compute actions fast enough for continuous, smooth execution.

**Approach**: Xiaomi-Robotics-0 is pre-trained on large-scale cross-embodiment robot trajectories and vision-language data for broad, generalizable action generation without catastrophically forgetting the base VLM's visual-semantic knowledge. Post-training introduces techniques for asynchronous execution to combat real-robot inference latency, and deployment carefully aligns the timesteps of consecutive predicted action chunks for seamless real-time rollouts.

**Key contributions**:
- Cross-embodiment pre-training that preserves visual-semantic knowledge.
- Post-training techniques for asynchronous execution against latency.
- Timestep alignment of action chunks for continuous, smooth rollouts.
- Fully open-sourced; runs fast on a consumer-grade GPU, SOTA across simulation benchmarks, high success on two bimanual dexterous real-robot tasks.

**Why it matters**: It lowers the practical barrier to running VLA models in real time on affordable hardware, fully open-sourced for robotics developers.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批文章無直接 VLA 論文，但 VLA 是具身智慧/機器人最前沿，與 agent、多模態趨勢相連。
- **同領域**：與 InternVLA-A1（2601.02456，統一理解+生成+動作）同屬 VLA 前沿；本篇更聚焦真機即時執行。
