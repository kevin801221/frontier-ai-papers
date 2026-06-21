# Diffusion Policy: Visuomotor Policy Learning via Action Diffusion

> 領域：Robotics ▸ Manipulation（操作）｜ arXiv [2303.04137](https://arxiv.org/abs/2303.04137) ｜ 發表 2023-03-07 ｜ [PDF](https://arxiv.org/pdf/2303.04137)

| 項目 | 內容 |
|------|------|
| 標題 | Diffusion Policy: Visuomotor Policy Learning via Action Diffusion |
| 作者 | Cheng Chi, Zhenjia Xu, Siyuan Feng, et al. |
| 發表 | 2023-03-07（arXiv 2303.04137） |
| 子領域 | Robotics ▸ Manipulation（機器人操作與抓取） |
| 一句話定位 | 2023｜用動作擴散做視覺運動策略,操作學習奠基(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2303.04137) ・ [PDF](https://arxiv.org/pdf/2303.04137) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：機器人視覺運動策略學習長期受限於多模態動作分佈、高維動作空間,以及訓練不穩定等難題,既有方法難以同時兼顧表現與穩健性。

**方法**：本文提出 Diffusion Policy,將機器人的視覺運動策略表示為「條件去噪擴散過程」。模型學習動作分佈分數函數的梯度,並在推論時透過一系列隨機 Langevin 動力學步驟,反覆對該梯度場做迭代優化以生成動作。為了在實體機器人上完整釋放擴散模型的潛力,論文導入了 receding horizon control(滾動視界控制)、視覺條件化,以及時序擴散 Transformer 等關鍵技術。

**關鍵貢獻**：
- 首次把條件去噪擴散用於視覺運動策略,在 4 個操作基準的 12 項任務上平均較 SOTA 提升 46.9%。
- 能優雅處理多模態動作分佈,適用於高維動作空間,並展現出色的訓練穩定性。
- 結合滾動視界控制、視覺條件化與時序擴散 Transformer 三項工程設計。
- 完整開源程式碼、資料與訓練細節,推動操作學習社群。

**為什麼重要**：作為機器人操作的奠基性工作,Diffusion Policy 開啟了用生成式擴散模型做策略學習的新世代,成為後續眾多操作與 VLA 方法的標準基線,屬必讀經典。

## 🇬🇧 English Summary

**Problem**: Visuomotor policy learning is hampered by multimodal action distributions, high-dimensional action spaces, and unstable training that prior methods struggle to handle together.

**Approach**: The paper introduces Diffusion Policy, representing the robot's visuomotor policy as a conditional denoising diffusion process. It learns the gradient of the action-distribution score function and iteratively refines actions at inference via stochastic Langevin dynamics steps. Key technical contributions include receding horizon control, visual conditioning, and a time-series diffusion transformer to unlock diffusion models on physical robots.

**Key contributions**:
- Achieves a 46.9% average improvement over prior SOTA across 12 tasks from 4 manipulation benchmarks.
- Gracefully handles multimodal action distributions, suits high-dimensional action spaces, and shows strong training stability.
- Combines receding horizon control, visual conditioning, and a time-series diffusion transformer.
- Publicly releases code, data, and training details.

**Why it matters**: A foundational work in manipulation, Diffusion Policy launched a new generation of generative policy learning and became a standard baseline for later manipulation and VLA methods — essential reading.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Manipulation — 機器人操作/抓取。Diffusion Policy 與 UMI 是此領域奠基必讀。
- **對轉職 Robotics Engineer 的價值**：掌握擴散策略是理解現代操作學習與 VLA 動作頭設計的入門基石。
- **與本專案關係**：擴散式操作策略後來被大量 VLA 與世界模型用作動作生成模組,是策略整合的核心元件。
