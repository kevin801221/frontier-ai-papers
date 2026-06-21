# Gemini Robotics: Bringing AI into the Physical World

> 領域：Robotics ▸ VLA（視覺語言動作）｜ arXiv [2503.20020](https://arxiv.org/abs/2503.20020) ｜ 發表 2025-03-25 ｜ [PDF](https://arxiv.org/pdf/2503.20020)

| 項目 | 內容 |
|------|------|
| 標題 | Gemini Robotics: Bringing AI into the Physical World |
| 作者 | Gemini Robotics Team, Saminda Abeyruwan, Joshua Ainslie, et al. |
| 發表 | 2025-03-25（arXiv 2503.20020） |
| 子領域 | Robotics ▸ VLA（視覺語言動作模型） |
| 一句話定位 | 2025-03｜DeepMind 把 Gemini 帶入物理世界的 VLA 旗艦 |
| 連結 | [Abstract](https://arxiv.org/abs/2503.20020) ・ [PDF](https://arxiv.org/pdf/2503.20020) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：大型多模態模型在數位領域已展現驚人的通才能力，但如何把這種能力轉移到機器人這類物理智能體上，仍是一大挑戰。

**方法**：本報告以 Gemini 2.0 為基礎，推出專為機器人設計的模型家族。先提出 Gemini Robotics-ER（具身推理）模型，將 Gemini 的多模態推理延伸到物理世界，強化空間與時間理解，支援物體偵測、指向、軌跡與抓取預測、多視角對應與 3D 邊界框預測。再以其為底建構 Gemini Robotics 這個 VLA 通才模型，可直接控制機器人執行動作。

**關鍵貢獻**：
- 提出 Gemini Robotics 與 Gemini Robotics-ER 兩個模型，把 Gemini 基礎模型延伸進物理世界。
- VLA 模型能執行流暢且反應靈敏的動作，對物體種類與位置變化具魯棒性，並能處理未見環境、遵循開放詞彙指令。
- 透過額外微調，可專精於長程高靈巧任務、僅以約 100 次示範學習新短程任務，並適配全新的機器人本體。
- 討論並處理此新類別機器人基礎模型相關的重要安全議題。

**為什麼重要**：這標誌著朝向通用機器人邁進的一大步，展示如何把頂尖多模態基礎模型的潛力落實到真實物理世界的操作中。

## 🇬🇧 English Summary

**Problem**: Large multimodal models show remarkable generalist abilities in digital domains, yet translating these capabilities to physical agents such as robots remains a significant challenge.

**Approach**: Built on Gemini 2.0, the work introduces a model family for robotics. Gemini Robotics-ER (Embodied Reasoning) extends Gemini's multimodal reasoning into the physical world with enhanced spatial and temporal understanding, supporting object detection, pointing, trajectory and grasp prediction, multi-view correspondence and 3D bounding box prediction. On top of it, Gemini Robotics is a VLA generalist model that directly controls robots.

**Key contributions**:
- Introduces both Gemini Robotics and Gemini Robotics-ER, extending the Gemini foundation into physical robotics.
- The VLA model executes smooth, reactive movements, is robust to object type and position variation, handles unseen environments, and follows open-vocabulary instructions.
- With fine-tuning, it specializes to long-horizon dexterous tasks, learns new short-horizon tasks from as few as 100 demonstrations, and adapts to novel robot embodiments.
- Addresses key safety considerations for this new class of robotics foundation models.

**Why it matters**: It marks a substantial step toward general-purpose robots, showing how frontier multimodal foundation models can realize AI's potential in the physical world.

---

## 🔗 關聯 (Related)

- **機器人子領域**：VLA — 把視覺+語言輸入直接映射成機器人動作。
- **對轉職 Robotics Engineer 的價值**：學習如何把通用多模態基礎模型「具身化」，以及 ER 推理層與 VLA 動作層分工的系統設計思路。
- **與本專案關係**：與現有 `papers/VLA/`（OpenVLA/π0/π0.5/GR00T 等 7 篇）互補，串起具身智慧脈絡。
