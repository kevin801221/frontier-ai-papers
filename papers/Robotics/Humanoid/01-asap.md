# ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills

> 領域：Robotics ▸ Humanoid（人形機器人）｜ arXiv [2502.01143](https://arxiv.org/abs/2502.01143) ｜ 發表 2025-02-03 ｜ [PDF](https://arxiv.org/pdf/2502.01143)

| 項目 | 內容 |
|------|------|
| 標題 | ASAP: Aligning Simulation and Real-World Physics for Learning Agile Humanoid Whole-Body Skills |
| 作者 | Tairan He, Jiawei Gao, Wenli Xiao, et al. |
| 發表 | 2025-02-03（arXiv 2502.01143） |
| 子領域 | Robotics ▸ Humanoid（人形機器人全身控制） |
| 一句話定位 | 2025-02｜對齊模擬與真實物理,學敏捷人形全身技能(CMU×NVIDIA) |
| 連結 | [Abstract](https://arxiv.org/abs/2502.01143) ・ [PDF](https://arxiv.org/pdf/2502.01143) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：人形機器人要做出敏捷、協調的全身動作,最大障礙是模擬與真實世界之間的動力學落差(dynamics mismatch)。傳統的系統辨識(SysID)與域隨機化(domain randomization)要嘛需要大量人工調參,要嘛產生過於保守、犧牲敏捷度的策略。

**方法**：ASAP 提出兩階段框架。第一階段在模擬中用重定向(retargeted)的人類動作資料,預訓練動作追蹤策略;第二階段把策略部署到真實世界並收集資料,訓練一個 delta(殘差)動作模型來補償動力學落差,再把該模型整合進模擬器以微調原策略,使其對齊真實世界動力學。

**關鍵貢獻**：
- 提出以 delta 殘差動作學習橋接 sim-to-real 落差的兩階段框架。
- 在三種遷移情境驗證：IsaacGym→IsaacSim、IsaacGym→Genesis、IsaacGym→真實 Unitree G1。
- 相較 SysID、DR 與 delta dynamics 等基線顯著降低追蹤誤差。
- 實現過去難以達成的高敏捷全身動作。

**為什麼重要**：它替人形機器人指出一條更具表現力、更敏捷的 sim-to-real 方向,直接在真實 Unitree G1 上驗證,對全身控制落地有實質意義。

## 🇬🇧 English Summary

**Problem**: Achieving agile, coordinated whole-body humanoid motion is blocked by the dynamics mismatch between simulation and reality. Existing SysID and domain randomization methods need heavy manual tuning or yield overly conservative policies that sacrifice agility.

**Approach**: ASAP is a two-stage framework. First, motion-tracking policies are pre-trained in simulation using retargeted human motion data. Second, policies are deployed in the real world to collect data for training a delta (residual) action model that compensates for the dynamics mismatch; ASAP then fine-tunes the pre-trained policies with this delta model integrated into the simulator to align with real-world dynamics.

**Key contributions**:
- A two-stage delta-action framework bridging the sim-to-real dynamics gap.
- Evaluation across three transfer settings: IsaacGym→IsaacSim, IsaacGym→Genesis, and IsaacGym→real Unitree G1.
- Significantly reduced tracking error versus SysID, DR, and delta-dynamics baselines.
- Enabling highly agile motions previously hard to achieve.

**Why it matters**: It points to a promising sim-to-real direction for more expressive, agile humanoids, validated directly on real hardware.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Humanoid — 人形機器人全身控制(whole-body control),當前最熱門方向(GR00T / Figure / Unitree)。
- **對轉職 Robotics Engineer 的價值**：掌握 delta action / 殘差學習補償 sim-to-real 落差,是部署真機策略的核心實戰技能。
- **與本專案關係**：ASAP 的 sim-to-real 殘差思路可與世界模型(以模擬產資料)、VLA(高階指令)銜接,共同構成全身控制的訓練閉環。
