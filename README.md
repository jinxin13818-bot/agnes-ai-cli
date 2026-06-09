# 🎬 Agnes AI CLI — 全球前十 AI Lab，全模态 API 永久免费

[English](README_EN.md) | 中文

> 一条命令，免费出图、出视频。
> 全球排名第9的 AI Lab，文本+图片+视频全模态 API **无限期免费**，无需绑卡，注册即用。
> 配上这个 CLI 工具，零成本开始创作。

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10+-blue" alt="Python">
  <img src="https://img.shields.io/badge/license-MIT-green" alt="License">
  <img src="https://img.shields.io/badge/API-完全免费-ff69b4" alt="Free API">
  <img src="https://img.shields.io/badge/平台-Windows%20%7C%20macOS%20%7C%20Linux-orange" alt="Platform">
</p>

> ⭐ 好用就点个 Star，让更多人白嫖全球前十的免费 AI！

---

## 💸 为什么是「完全免费」

| 对比 | 其他平台 | Agnes AI |
|------|---------|----------|
| 文生图 | $3/1000张 | **$0 免费** |
| 文生视频 | $0.3/分钟 | **$0 免费** |
| 文本对话 | $0.03/1M tokens | **$0 免费** |
| 绑卡 | 要 | **不需要** |
| 免费期限 | 限量/限时 | **无限期** |
| 视频音轨 | 大多没有 | **自带音轨** |

> Agnes AI 2026年6月1日起全面免费，全球 AI Lab 排名第9。注册地址：[platform.agnes-ai.com](https://platform.agnes-ai.com/)

---

## 🎯 能做什么

```
一条命令 = 一张图 / 一段视频（带音轨）
```

| 功能 | 命令 | 示例 |
|------|------|------|
| 📷 文生图 | `image` | `python agnes_api.py image "一只戴墨镜的猫"` |
| 🎨 图编辑 | `image --file` | `python agnes_api.py image "变成赛博朋克风格" -f 原图.png` |
| 🎬 文生视频 | `video` | `python agnes_api.py video "龙在夕阳下苏醒" --frames 121 --wait` |
| 🖼️ 图生视频 | `video --file` | `python agnes_api.py video "让这张照片动起来" -f 场景.jpg --wait` |
| 🔍 查进度 | `status` | `python agnes_api.py status <task_id> --wait` |

---

## 🚀 2 分钟跑起来

### 1. 注册（1 分钟）

打开 [platform.agnes-ai.com](https://platform.agnes-ai.com/)，注册 → 创建 API Key。

### 2. 克隆 + 配置

```bash
git clone https://github.com/jinxin13818-bot/agnes-ai-cli.git
cd agnes-ai-cli

# 设置 API Key
export AGNES_API_KEY=sk-your-key-here
```

### 3. 开始创作

```bash
# 生成一张图
python agnes_api.py image "a cat wearing sunglasses"

# 生成一段 5 秒视频（带音轨）
python agnes_api.py video "海浪拍打礁石，慢镜头" --frames 121 --wait
```

**无需 pip install 任何东西。** 纯 Python 标准库，Python 3.10+ 就能跑。

---

## 🧠 技术内幕

```
CLI 参数 → agnes_api.py → Agnes AI API (apihub.agnes-ai.com)
                                ↓
                         文生图 / 图编辑 / 文生视频 / 图生视频
                                ↓
                         返回图片 URL 或视频文件
```

188 行，零外部依赖，跨平台。视频支持 `--wait` 自动轮询等待完成。

---

## 📁 文件地图

```
agnes-ai-cli/
├── agnes_api.py          ← 全部代码，188 行
├── requirements.txt      ← 无需额外依赖
├── .gitignore
├── LICENSE
├── README.md
├── README_EN.md
└── coffee.jpg
```

---

## ☕ 请我喝杯咖啡

API 免费、代码开源，你唯一花的可能是一杯咖啡钱——

<p align="center">
  <img src="coffee.jpg" width="200" alt="请我喝咖啡">
</p>

深夜调视频参数、跟 8n+1 帧数公式死磕、轮询等到凌晨……代码免费，咖啡不免费 😄

---

## 📄 License

MIT — 随便改，随便用，记得 Star ⭐
