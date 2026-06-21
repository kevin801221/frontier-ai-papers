# SAM 3D: 3Dfy Anything in Images

> 領域：CV（電腦視覺） ｜ arXiv [2511.16624](https://arxiv.org/abs/2511.16624) ｜ 發表 2025-11-20 ｜ [PDF](https://arxiv.org/pdf/2511.16624)

| 項目 | 內容 |
|------|------|
| 標題 | SAM 3D: 3Dfy Anything in Images |
| 作者 | SAM 3D Team, Xingyu Chen, Fu-Jen Chu, et al. |
| 發表 | 2025-11-20（arXiv 2511.16624） |
| 領域 | CV（電腦視覺） |
| 一句話定位 | 2025-11｜SAM 3D，從單張影像 3D 化任意物件（CVPR 2026 top） |
| 連結 | [Abstract](https://arxiv.org/abs/2511.16624) ・ [PDF](https://arxiv.org/pdf/2511.16624) |

---

## 🇹🇼 繁體中文總整理

**核心問題**：從單張影像重建物件的 3D 形狀、紋理與擺放（layout）一直很難，尤其在自然影像中——遮擋與場景雜亂普遍存在，模型必須仰賴上下文的視覺辨識線索才能補全看不見的部分。更根本的瓶頸是「資料障礙」：高品質、視覺對齊的 3D 重建標註資料極度稀缺。

**方法**：SAM 3D 是一個視覺對齊（visually grounded）的生成式 3D 物件重建模型，從單張影像預測幾何、紋理與擺放。其關鍵是一條「人類 + 模型在環（human- and model-in-the-loop）」的標註流程，以前所未有的規模產生視覺對齊的 3D 重建資料；再透過現代多階段訓練框架，結合合成資料預訓練與真實世界對齊，突破 3D 資料障礙。

**關鍵貢獻**：
- 從單張自然影像同時重建幾何、紋理與場景擺放的生成式模型。
- 人類 + 模型在環標註流程，大規模產生視覺對齊 3D 資料，打破 3D 資料障礙。
- 結合合成預訓練與真實對齊的多階段訓練框架，擅長處理遮擋與雜亂場景。
- 在真實物件與場景的人類偏好測試中達至少 5:1 勝率，並將釋出程式碼、權重、線上 demo 與新的 in-the-wild 3D 重建基準。

**為什麼重要**：它把 SAM 系列從 2D 分割延伸到 3D 重建，讓「把影像中任意物件 3D 化」變得實用，對 AR/VR、機器人、3D 內容生成等都是基礎能力。

## 🇬🇧 English Summary

**Problem**: Reconstructing an object's 3D geometry, texture, and layout from a single image is hard in natural images, where occlusion and clutter dominate and context-based recognition cues matter—compounded by a severe scarcity of visually grounded 3D training data (the "3D data barrier").

**Approach**: SAM 3D is a generative model for visually grounded 3D object reconstruction from a single image. It relies on a human- and model-in-the-loop pipeline that annotates object shape, texture, and pose at unprecedented scale, then trains in a multi-stage framework combining synthetic pretraining with real-world alignment.

**Key contributions**:
- Single-image generative reconstruction of geometry, texture, and layout.
- A human- and model-in-the-loop pipeline breaking the 3D data barrier.
- Multi-stage training (synthetic pretraining + real-world alignment) robust to occlusion and clutter.
- At least a 5:1 win rate in human preference tests; code, weights, demo, and a new in-the-wild benchmark to be released.

**Why it matters**: It extends the SAM lineage from 2D segmentation into practical 3D reconstruction, a foundational capability for AR/VR, robotics, and 3D content creation.

---

## 🔗 關聯 (Related)

- **本專案相關文章**：02 MediaPipe、06 UniCorrn（CVPR 2026 對應匹配）、12 RF-DETR。SAM 3D 是 SAM 分割系列的 3D 新作，與本專案文章 06 UniCorrn（跨影像/影片對應匹配）同屬 3D / 對應視覺前沿——一個建立跨視圖的像素對應，一個從單圖重建 3D 結構，共同推進「理解場景的 3D / 對應幾何」這條路線。
- **同領域**：與 SAM 系列分割、3D 重建及視覺 grounding 研究方向相承。
