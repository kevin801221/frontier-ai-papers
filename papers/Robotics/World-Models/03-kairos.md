# Kairos: A Native World Model Stack for Physical AI

> 領域：Robotics ▸ World Models（世界模型）｜ arXiv [2606.16533](https://arxiv.org/abs/2606.16533) ｜ 發表 2026-06-15 ｜ [PDF](https://arxiv.org/pdf/2606.16533)

| 項目 | 內容 |
|------|------|
| 標題 | Kairos: A Native World Model Stack for Physical AI |
| 作者 | Kairos Team, Fei Wang, Shan You, et al. |
| 發表 | 2026-06-15（arXiv 2606.16533） |
| 子領域 | Robotics ▸ World Models（世界模型，讓機器人預測與規劃） |
| 一句話定位 | 2026-06｜為 Physical AI 打造的原生世界模型堆疊(Kairos) |
| 連結 | [Abstract](https://arxiv.org/abs/2606.16533) ・ [PDF](https://arxiv.org/pdf/2606.16533) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：世界模型正從被動的視覺生成器，轉變為物理 AI 的基礎性、可運行基礎設施。它必須能從異質經驗中原生取得世界知識、在長時程中維持持續狀態，並在真實部署限制下高效執行。如何同時滿足這三點，是現有方法的缺口。

**方法**：提出 Kairos 原生世界模型堆疊，圍繞「學世界、維世界、跑世界」三層設計。(1) 學世界：以原生預訓練範式搭配跨形態資料課程（Cross-Embodiment Data Curriculum），把開放世界影片、人類行為資料與機器人互動組織成漸進式發展路徑。(2) 維世界：在原生統一架構中整合理解、生成與預測，採用混合線性時間注意力（Hybrid Linear Temporal Attention）。(3) 跑世界：以部署感知的系統協同設計，支援伺服器與消費級硬體上的低延遲 rollout。

**關鍵貢獻**：
- 原生預訓練範式 + 跨形態資料課程，把多源經驗整合為漸進學習路徑。
- 混合線性時間注意力：滑動窗口捕捉局部、擴張滑窗捕捉中程、閘控線性注意力維持全域持久記憶。
- 提出形式化理論界限，證明此時間分解嚴格限制誤差累積，數學上保證長時程狀態傳播。
- 部署感知系統協同設計，於伺服器與消費級硬體支援低延遲觀察-動作-回饋迴路。

**為什麼重要**：在具身世界模型、長時程與動作策略基準上達頂尖水準，並兼顧效率與能力，將世界模型定位為未來可自我演化物理智能的運行基礎。

## 🇬🇧 English Summary

**Problem**: World models are shifting from passive visual generators to operational infrastructure for Physical AI. They must natively acquire world knowledge from heterogeneous experience, maintain persistent state over long horizons, and run efficiently under real deployment constraints.

**Approach**: Kairos is a native world model stack built around three pillars. It learns the world via a Native Pre-training Paradigm governed by a Cross-Embodiment Data Curriculum over open-world videos, human behavior data, and robot interactions. It maintains the world with a Native Unified Architecture using Hybrid Linear Temporal Attention (sliding-window, dilated-window, and gated linear attention for global memory). It runs the world through Deployment-Aware System Co-Design.

**Key contributions**:
- Native pre-training paradigm plus cross-embodiment data curriculum for progressive learning.
- Hybrid Linear Temporal Attention combining local, mid-range, and persistent global memory.
- Formal theoretical bounds guaranteeing limited error accumulation across long horizons.
- Deployment-aware co-design enabling low-latency rollouts on server and consumer hardware.

**Why it matters**: It reaches top-level performance on embodied world-model, long-horizon, and action-policy benchmarks with a strong efficiency-capability trade-off, positioning world models as an operational foundation for self-evolving physical intelligence.

---

## 🔗 關聯 (Related)

- **機器人子領域**：World Models — 學習環境動態，讓機器人想像/預測/規劃(Cosmos、V-JEPA 2 為代表)。
- **對轉職 Robotics Engineer 的價值**：Kairos 把世界模型當成「可部署系統」來工程化，理解其長時程記憶與低延遲協同設計，是切入 production 級物理 AI 的進階能力。
- **與本專案關係**：Kairos 統一了理解、生成、預測，並支援觀察-動作-回饋迴路，是把 world 與 action 整併成 world-action model 的工程化範例。其中一篇是 survey，請當綜述總結。
