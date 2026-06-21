# HumanPlus: Humanoid Shadowing and Imitation from Humans

> 領域：Robotics ▸ Humanoid（人形機器人）｜ arXiv [2406.10454](https://arxiv.org/abs/2406.10454) ｜ 發表 2024-06-15 ｜ [PDF](https://arxiv.org/pdf/2406.10454)

| 項目 | 內容 |
|------|------|
| 標題 | HumanPlus: Humanoid Shadowing and Imitation from Humans |
| 作者 | Zipeng Fu, Qingqing Zhao, Qi Wu, et al. |
| 發表 | 2024-06-15（arXiv 2406.10454） |
| 子領域 | Robotics ▸ Humanoid（人形機器人全身控制） |
| 一句話定位 | 2024-06｜從人類影片做人形 shadowing 與模仿學習(Stanford) |
| 連結 | [Abstract](https://arxiv.org/abs/2406.10454) ・ [PDF](https://arxiv.org/pdf/2406.10454) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：打造與人類相似形態機器人的核心論點,是能借用龐大的人類資料來訓練。但實務上一直困難:人形感知與控制複雜、人形與人類在形態與致動上仍有物理落差,且缺乏讓人形從第一人稱(egocentric)視覺自主學技能的資料流程。

**方法**：論文提出讓人形從人類資料學習動作與自主技能的全端系統。先在模擬中用既有 40 小時人類動作資料、以強化學習訓練低階策略;該策略遷移到真實世界後,人形可僅憑 RGB 相機即時跟隨人類身體與手部動作(即 shadowing)。透過 shadowing,人類操作者可遙操作人形以收集全身資料;再用第一人稱視覺做監督式行為克隆(behavior cloning),訓練自主技能策略。

**關鍵貢獻**：
- 提出人形從人類資料學動作與技能的全端系統。
- 以 RL 在 40 小時人類動作資料上訓低階策略並 sim-to-real。
- 僅用 RGB 相機即可即時 shadowing 人類全身與手部動作。
- 在自製 33 自由度、180cm 人形上,以最多 40 次示範自主完成穿鞋起身行走、卸貨、摺衣、整理、打字、與機器人打招呼等任務,成功率 60-100%。

**為什麼重要**：它打通了「人類示範→人形遙操作收資料→自主技能」的資料閉環,讓人形能直接吸收海量人類資料,是人形學習可規模化的重要一步。

## 🇬🇧 English Summary

**Problem**: A key argument for human-like robots is leveraging massive human data for training, yet this remains hard: humanoid perception and control are complex, physical gaps in morphology and actuation persist, and there is no data pipeline for humanoids to learn autonomous skills from egocentric vision.

**Approach**: The paper introduces a full-stack system for humanoids to learn motion and autonomous skills from human data. A low-level policy is trained in simulation via RL on 40 hours of existing human motion data, then transferred to the real world, letting the humanoid follow human body and hand motion in real time from only an RGB camera (shadowing). Operators teleoperate via shadowing to collect whole-body data, then supervised behavior cloning on egocentric vision trains autonomous skill policies.

**Key contributions**:
- A full-stack system for humanoids to learn motion and skills from human data.
- RL-trained low-level policy on 40 hours of human motion, transferred sim-to-real.
- Real-time shadowing of human whole-body and hand motion from a single RGB camera.
- On a custom 33-DoF, 180cm humanoid, autonomously completing tasks (donning shoes to stand and walk, unloading, folding, rearranging, typing, greeting) at 60-100% success with up to 40 demonstrations.

**Why it matters**: It closes the loop from human demonstration to teleoperated data collection to autonomous skills, letting humanoids absorb abundant human data—a key step toward scalable humanoid learning.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Humanoid — 人形機器人全身控制(whole-body control),當前最熱門方向(GR00T / Figure / Unitree)。
- **對轉職 Robotics Engineer 的價值**：掌握 shadowing 遙操作資料收集 + 行為克隆,是人形機器人資料工程與模仿學習的核心實戰流程。
- **與本專案關係**：HumanPlus 的人類資料管線可餵養 VLA 訓練,並與世界模型、sim2real 共同支撐人形技能規模化。
