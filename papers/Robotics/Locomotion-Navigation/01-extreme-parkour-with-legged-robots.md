# Extreme Parkour with Legged Robots

> 領域：Robotics ▸ Locomotion/Navigation（移動與導航）｜ arXiv [2309.14341](https://arxiv.org/abs/2309.14341) ｜ 發表 2023-09-25 ｜ [PDF](https://arxiv.org/pdf/2309.14341)

| 項目 | 內容 |
|------|------|
| 標題 | Extreme Parkour with Legged Robots |
| 作者 | Xuxin Cheng, Kexin Shi, Ananye Agarwal, et al. |
| 發表 | 2023-09-25（arXiv 2309.14341） |
| 子領域 | Robotics ▸ Locomotion/Navigation（腿足移動控制與視覺導航） |
| 一句話定位 | 2023-09｜腿足機器人極限跑酷,端到端視覺運動(必讀) |
| 連結 | [Abstract](https://arxiv.org/abs/2309.14341) ・ [PDF](https://arxiv.org/pdf/2309.14341) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：人類能以高度動態的方式跨越障礙進行跑酷,需要精準的眼-肌肉協調。讓機器人達成同樣任務,傳統做法是把感知、致動與控制各自工程化到極低容差,因此只能侷限在實驗室裡預先設定好的障礙路線。

**方法**：本文在一台低成本小型機器人上實作,該機器人致動不精準,僅靠單顆前向深度相機感知,而該相機低頻、抖動且易產生雜訊。作者證明:一個直接從相機影像運作的單一神經網路策略,在模擬中以大規模強化學習訓練,即可克服不精準的感測與致動,端到端輸出高精準的控制行為。

**關鍵貢獻**：
- 端到端:從相機影像直接到控制,無需獨立工程化感知與控制模組。
- 在模擬中用大規模 RL 訓練單一策略,克服低頻抖動相機與不精準致動。
- 展示高跳(障礙物為機身 2 倍高)、跳遠(跨越 2 倍機身長的縫隙)、倒立、奔跑越過傾斜坡道等敏捷動作。
- 能泛化到具不同物理性質的新障礙路線。

**為什麼重要**：證明低成本硬體加上模擬中的大規模 RL,可取代昂貴的高精度工程,把腿足機器人的敏捷移動推進到真實、未受控的環境,是腿足 locomotion 的奠基必讀。

## 🇬🇧 English Summary

**Problem**: Humans perform parkour by traversing obstacles in a highly dynamic fashion requiring precise eye-muscle coordination. Classically, robots achieve this by independently engineering perception, actuation, and control to very low tolerances, restricting them to tightly controlled settings such as predetermined obstacle courses in labs.

**Approach**: The authors use a small, low-cost robot with imprecise actuation and a single front-facing depth camera that is low-frequency, jittery, and prone to artifacts. A single neural-net policy operating directly from a camera image, trained in simulation with large-scale RL, overcomes the imprecise sensing and actuation to output highly precise control behavior end-to-end.

**Key contributions**:
- An end-to-end, camera-to-control policy that needs no separately engineered perception and control systems.
- Large-scale RL training in simulation that tolerates a low-frequency, jittery camera and imprecise actuation.
- Demonstrated agile skills: high jumps over obstacles 2x its height, long jumps across gaps 2x its length, handstands, and running across tilted ramps.
- Generalization to novel obstacle courses with different physical properties.

**Why it matters**: It shows that cheap hardware plus large-scale RL in simulation can replace costly high-precision engineering, pushing agile legged locomotion into real, uncontrolled environments.

---

## 🔗 關聯 (Related)

- **機器人子領域**：Locomotion/Navigation — 腿足移動控制與視覺導航。Extreme Parkour 與 ViNT 是奠基必讀。
- **對轉職 Robotics Engineer 的價值**：示範如何用模擬大規模 RL 與端到端策略,把低成本、雜訊感測的硬體轉化為敏捷可靠的真實移動能力。
- **與本專案關係**：移動能力提供「到得了」的基礎,可與操作(抓取)、人形全身控制整合成能在真實場景自主行動的完整機器人。
