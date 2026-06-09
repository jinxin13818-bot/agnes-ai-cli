# 🎬 Agnes AI CLI — Top 10 Global AI Lab, Fully Free Multimodal API

[中文](README.md) | English

> One command. Free images. Free videos.
> The world's #9 AI Lab opened its text + image + video API — **free, forever, no credit card required**.
> Pair it with this CLI, and you start creating at zero cost.

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/API-Completely_Free-ff69b4" alt="Free API">
  <img src="https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-orange" alt="Platform">
</p>

> ⭐ Star this repo — help more people discover a top-10 AI Lab that's actually free!

---

## 💸 Why "Completely Free" Matters

| What | Other platforms | Agnes AI |
|------|----------------|----------|
| Text-to-Image | $3 per 1000 images | **$0 free** |
| Text-to-Video | $0.3 per minute | **$0 free** |
| Text chat | $0.03 per 1M tokens | **$0 free** |
| Credit card | Required | **Not needed** |
| Free tier | Limited / time-capped | **No limits, no expiry** |
| Video audio track | Usually none | **Built-in audio** |

> Agnes AI went fully free on June 1, 2026. Ranked #9 globally among AI labs. Sign up at [platform.agnes-ai.com](https://platform.agnes-ai.com/)

---

## 🎯 What You Can Do

```
One command = one image / one video (with audio)
```

| Feature | Command | Example |
|---------|---------|---------|
| 📷 Text→Image | `image` | `python agnes_api.py image "a cat wearing sunglasses"` |
| 🎨 Image Edit | `image --file` | `python agnes_api.py image "make it cyberpunk" -f photo.png` |
| 🎬 Text→Video | `video` | `python agnes_api.py video "dragon waking at sunset" --frames 121 --wait` |
| 🖼️ Image→Video | `video --file` | `python agnes_api.py video "bring this to life" -f scene.jpg --wait` |
| 🔍 Check status | `status` | `python agnes_api.py status <task_id> --wait` |

---

## 🚀 Get Running in 2 Minutes

### 1. Sign Up (1 minute)

Go to [platform.agnes-ai.com](https://platform.agnes-ai.com/), register, create an API key.

### 2. Clone & Configure

```bash
git clone https://github.com/jinxin13818-bot/agnes-ai-cli.git
cd agnes-ai-cli

# Set your API key
export AGNES_API_KEY=sk-your-key-here
```

### 3. Start Creating

```bash
# Generate an image
python agnes_api.py image "a cat wearing sunglasses"

# Generate a 5-second video (with audio)
python agnes_api.py video "waves crashing on rocks, slow motion" --frames 121 --wait
```

**No pip install needed.** Pure Python standard library. Python 3.10+ is all you need.

---

## 🧠 Under the Hood

```
CLI args → agnes_api.py → Agnes AI API (apihub.agnes-ai.com)
                                ↓
                   Text→Image / Image Edit / Text→Video / Image→Video
                                ↓
                        Returns image URL or video file
```

188 lines, zero dependencies, cross-platform. Video mode supports `--wait` for auto-polling until complete.

---

## 📁 File Map

```
agnes-ai-cli/
├── agnes_api.py          ← All code, 188 lines
├── requirements.txt      ← No dependencies needed
├── .gitignore
├── LICENSE
├── README.md
├── README_EN.md
└── coffee.jpg
```

---

## ☕ Buy Me a Coffee

API is free. Code is open source. The only thing you might spend is a coffee—

<p align="center">
  <img src="coffee.jpg" width="200" alt="Buy me a coffee">
</p>

Late nights tuning video params, wrestling with 8n+1 frame formulas, polling till 3am… Code is free, coffee is not 😄

---

## 📄 License

MIT — use it, remix it, just don't forget to ⭐ Star.
