# DexSim2Real: Foundation Model-Guided Sim-to-Real Transfer for Generalizable Dexterous Manipulation

> 領域：Robotics ▸ Dexterous/Tactile（靈巧手與觸覺）｜ arXiv [2605.05241](https://arxiv.org/abs/2605.05241) ｜ 發表 2026-05-03 ｜ [PDF](https://arxiv.org/pdf/2605.05241)

| 項目 | 內容 |
|------|------|
| 標題 | DexSim2Real: Foundation Model-Guided Sim-to-Real Transfer for Generalizable Dexterous Manipulation |
| 作者 | Zijian Zeng, Fei Ding, Huiming Yang, et al. |
| 發表 | 2026-05-03（arXiv 2605.05241） |
| 子領域 | Robotics ▸ Dexterous/Tactile（靈巧手操作與觸覺感測） |
| 一句話定位 | 2026-05｜foundation model 引導的靈巧操作 sim2real(DexSim2Real) |
| 連結 | [Abstract](https://arxiv.org/abs/2605.05241) ・ [PDF](https://arxiv.org/pdf/2605.05241) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：Sim-to-real（模擬到真實）遷移仍是把模擬中學到的靈巧操作策略部署到真機的關鍵瓶頸。既有方法依賴人工設計的 domain randomization（域隨機化）或任務專屬調適,泛化性受限,難以橫跨多樣的操作情境。

**方法**：作者提出 DexSim2Real,以視覺-語言基礎模型來彌合靈巧操作的 sim-to-real 落差,整合三個元件:(1) Foundation Model-Guided Domain Randomization（FM-DR）,用視覺-語言模型當「視覺真實感評審」,透過閉迴路 CMA-ES 優化模擬參數,以直接視覺回饋補足如 DrEureka 的純文字方法;(2) Tactile-Visual Cross-Attention Policy（TVCAP）,將跨注意力的視觸覺融合改造為適用於零樣本 sim-to-real RL;(3) Progressive Skill Curriculum（PSC）,在 LLM 任務分解之上加入針對接觸密集任務的難度排程器。

**關鍵貢獻**：
- FM-DR:以視覺-語言模型作真實感評審,閉迴路優化模擬參數。
- TVCAP:跨注意力視觸覺融合策略,支援零樣本 sim-to-real RL。
- PSC:結合 LLM 任務分解與難度排程的漸進式技能課程。
- 六項挑戰任務盲測下,真機平均成功率 78.2%,優於 DrEureka 與 DeXtreme,並把 sim-to-real 落差縮到僅 8.3%。

**為什麼重要**：它把基礎模型當成 sim-to-real 的「自動化評審與課程設計者」,並結合觸覺融合,提供了一條可泛化、減少人工調參的靈巧操作落地路徑。

## 🇬🇧 English Summary

**Problem**: Sim-to-real transfer remains a critical bottleneck for deploying simulation-trained dexterous manipulation policies on real robots. Existing approaches rely on hand-designed domain randomization or task-specific adaptation, limiting generalization across diverse scenarios.

**Approach**: DexSim2Real uses vision-language foundation models to bridge the sim-to-real gap via three components: (1) Foundation Model-Guided Domain Randomization (FM-DR), using a vision-language model as a visual-realism critic to optimize simulation parameters through closed-loop CMA-ES, complementing text-based methods like DrEureka with direct visual feedback; (2) a Tactile-Visual Cross-Attention Policy (TVCAP) adapting cross-attention visuo-tactile fusion to zero-shot sim-to-real RL; and (3) a Progressive Skill Curriculum (PSC) building on LLM task decomposition with a difficulty scheduler for contact-rich tasks.

**Key contributions**:
- FM-DR: a vision-language realism critic that closes the loop on simulation parameter optimization.
- TVCAP: cross-attention visuo-tactile fusion policy for zero-shot sim-to-real RL.
- PSC: LLM-decomposed progressive curriculum with a difficulty scheduler.
- 78.2% average real-world success under blinded evaluation over six tasks, beating DrEureka and DeXtreme and shrinking the sim-to-real gap to 8.3%.

**Why it matters**: It repurposes foundation models as automated critics and curriculum designers for sim-to-real and pairs them with tactile fusion, offering a generalizable, less hand-tuned path to deployable dexterity.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Dexterous/Tactile — 靈巧手與觸覺感測,接觸密集的精細操作(in-hand manipulation)。
- **對轉職 Robotics Engineer 的價值**：掌握以基礎模型自動化域隨機化與課程設計、再搭配視觸覺融合,是降低 sim-to-real 人工成本的實用工程套路。
- **與本專案關係**：觸覺融合 + 視覺真實感評審補足純視覺 VLA 在 sim-to-real 與接觸控制上的不足,讓策略更易跨越模擬與真實的鴻溝。
