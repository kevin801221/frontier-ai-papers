# InternVLA-A1: Unifying Understanding, Generation and Action for Robotic Manipulation

> 領域：VLA（視覺語言動作模型） ｜ arXiv [2601.02456](https://arxiv.org/abs/2601.02456) ｜ 發表 2026-01-05 ｜ [PDF](https://arxiv.org/pdf/2601.02456)

| 項目 | 內容 |
|------|------|
| 標題 | InternVLA-A1: Unifying Understanding, Generation and Action for Robotic Manipulation |
| 作者 | Junhao Cai, Zetao Cai, Jiafei Cao, et al. |
| 發表 | 2026-01-05（arXiv 2601.02456） |
| 領域 | VLA（視覺語言動作模型） |
| 一句話定位 | 2026-01｜InternVLA-A1，統一理解+生成+動作的 VLA |
| 連結 | [Abstract](https://arxiv.org/abs/2601.02456) ・ [PDF](https://arxiv.org/pdf/2601.02456) |

---

## 🇹🇼 繁體中文總整理

> 先給非機器人讀者：VLA（視覺語言動作模型）就是把「看到的畫面 + 文字指令」直接映射成「機器人要做的動作」，是讓 AI 從會講話進到會動手的關鍵橋樑。

**核心問題**：主流 VLA 多建立在多模態大語言模型（MLLM）之上，語意理解很強，卻天生缺乏推演「物理世界動態」的能力。近期改走世界模型（以影片預測為形式）的方法，又往往缺乏語意基礎，且容易被影片預測誤差拖累、表現脆弱。如何同時兼顧「語意理解」與「動態預測」是核心難題。

**方法**：InternVLA-A1 採用統一的 Mixture-of-Transformers 架構，協調三個專家分別負責場景理解、視覺前瞻生成（visual foresight）與動作執行，三者透過統一的 masked self-attention 機制無縫互動。模型建立在 InternVL3 與 Qwen3-VL 之上，分別訓練 2B 與 3B 規模，並在真實機器人資料、合成模擬資料與人類影片等異質來源（逾 6.92 億幀）上預訓練，藉此善用模擬資料多樣性並縮小 sim-to-real 落差。

**關鍵貢獻**：
- 用單一 Mixture-of-Transformers 統一「理解 + 生成 + 動作」三種能力。
- 以視覺前瞻生成補足物理動態推演，並用統一 masked self-attention 串接三專家。
- 跨真實、模擬、人類影片的混合訓練（逾 692M 幀），縮小 sim-to-real 差距。
- 12 項真實任務與模擬基準上勝過 pi0.5：靜態操作 +4.4%、RoboTwin 2.0 +2.6%、動態操作大幅 +26.7%。

**為什麼重要**：它示範了如何讓 VLA 同時「懂語意」又「會預測物理後果」，特別是在動態操作上的大幅提升，是具身智慧邁向真實世界可靠操作的重要一步。

## 🇬🇧 English Summary

> For non-roboticists: a VLA (Vision-Language-Action) model maps visual input plus language instructions directly into robot actions, turning a talking AI into one that physically acts.

**Problem**: Most VLA models are built on MLLMs with strong semantics but no grasp of physical-world dynamics. Newer world-model approaches via video prediction lack semantic grounding and are brittle to prediction errors.

**Approach**: InternVLA-A1 uses a unified Mixture-of-Transformers coordinating three experts—scene understanding, visual foresight generation, and action execution—interacting through a unified masked self-attention mechanism. Built on InternVL3 and Qwen3-VL at 2B and 3B scales, it is pre-trained on heterogeneous real-robot, synthetic, and human-video data spanning over 692M frames to shrink the sim-to-real gap.

**Key contributions**:
- Unifies understanding, generation, and action in one Mixture-of-Transformers.
- Adds visual foresight to model physical dynamics, linked via masked self-attention.
- Hybrid training across real, simulated, and human-video sources (692M+ frames).
- Beats pi0.5: +4.4% static manipulation, +2.6% on RoboTwin 2.0, +26.7% dynamic manipulation.

**Why it matters**: It shows how a VLA can be both semantically grounded and dynamics-aware, with notable gains on dynamic manipulation—key for reliable embodied AI in the real world.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：本批文章無直接 VLA 論文，但 VLA 是具身智慧/機器人最前沿，與 agent、多模態趨勢相連。
- **同領域**：與小米開源高效 VLA（Xiaomi-Robotics-0, 2602.12684）同屬 VLA 即時操作前沿。
