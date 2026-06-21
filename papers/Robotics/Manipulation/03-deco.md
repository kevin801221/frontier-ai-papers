# DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation with a Plugin Tactile Adapter

> 領域：Robotics ▸ Manipulation（操作）｜ arXiv [2602.05513](https://arxiv.org/abs/2602.05513) ｜ 發表 2026-02-05 ｜ [PDF](https://arxiv.org/pdf/2602.05513)

| 項目 | 內容 |
|------|------|
| 標題 | DECO: Decoupled Multimodal Diffusion Transformer for Bimanual Dexterous Manipulation with a Plugin Tactile Adapter |
| 作者 | Xukun Li, Yu Sun, Lei Zhang, et al. |
| 發表 | 2026-02-05（arXiv 2602.05513） |
| 子領域 | Robotics ▸ Manipulation（機器人操作與抓取） |
| 一句話定位 | 2026-02｜雙手操作的解耦多模態擴散 Transformer(DECO) |
| 連結 | [Abstract](https://arxiv.org/abs/2602.05513) ・ [PDF](https://arxiv.org/pdf/2602.05513) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：雙手靈巧操作需要整合多模態輸入才能完成複雜的真實任務,但如何有效結合視覺、本體感覺與觸覺等不同模態,仍是一大挑戰。

**方法**：本文提出 DECO,一個解耦式的多模態擴散 Transformer。它透過專屬的條件化路徑,將視覺、本體感覺與觸覺訊號分離處理,實現結構化且可控的多模態整合;同時搭配一個輕量化 adapter,以參數高效的方式注入額外訊號。除了模型,作者也釋出 DECO-50 資料集:針對含觸覺感測的雙手靈巧操作,於真實雙臂機器人上以遙操作採集,共 50 小時資料、超過 500 萬幀。模型在 DECO-50 上訓練,並進行超過 2,000 次真實機器人 rollout 評測。

**關鍵貢獻**：
- 解耦多模態擴散 Transformer,以專屬條件化路徑分離視覺、本體感覺與觸覺。
- 輕量觸覺 adapter,僅微調不到 10% 參數即可注入訊號。
- 釋出 DECO-50 資料集:50 小時、超過 500 萬幀的真實雙手靈巧操作含觸覺資料。
- 全任務平均成功率 72.25%,較基線提升 21%;觸覺 adapter 再帶來 10.25% 平均提升,在接觸密集任務上增益達 20%。

**為什麼重要**：DECO 展示了如何以可控、參數高效的方式把觸覺整合進雙手靈巧操作,並提供大規模真實多模態資料集,為接觸密集型操作研究奠定實用基礎。

## 🇬🇧 English Summary

**Problem**: Bimanual dexterous manipulation requires integrating multimodal inputs for complex real-world tasks, but effectively combining vision, proprioception, and tactile signals remains challenging.

**Approach**: The paper proposes DECO, a decoupled multimodal diffusion transformer that disentangles vision, proprioception, and tactile signals through specialized conditioning pathways for structured, controllable integration, with a lightweight adapter for parameter-efficient injection of extra signals. Alongside it, the authors release DECO-50 — 50 hours and over 5M frames of teleoperated, tactile-equipped bimanual dexterous data on real dual-arm robots — and evaluate via over 2,000 robot rollouts.

**Key contributions**:
- A decoupled multimodal diffusion transformer separating vision, proprioception, and tactile via dedicated conditioning paths.
- A lightweight tactile adapter injecting signals while tuning under 10% of parameters.
- The DECO-50 dataset: 50 hours, over 5M frames of real bimanual dexterous tactile data.
- 72.25% average success (21% over baseline); the tactile adapter adds 10.25% on average and 20% on contact-rich tasks.

**Why it matters**: DECO shows how to integrate touch into bimanual dexterous manipulation in a controllable, parameter-efficient way, and contributes a large-scale real multimodal dataset for contact-rich research.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Manipulation — 機器人操作/抓取。Diffusion Policy 與 UMI 是此領域奠基必讀。
- **對轉職 Robotics Engineer 的價值**：理解多模態(尤其觸覺)融合與 adapter 微調,是打造接觸密集型靈巧操作系統的實戰能力。
- **與本專案關係**：DECO 的擴散 Transformer 與觸覺條件化可作為 VLA/世界模型動作頭的多模態強化模組。
