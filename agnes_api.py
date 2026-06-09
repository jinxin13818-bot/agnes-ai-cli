#!/usr/bin/env python3
"""Agnes AI API — 文生图 / 图编辑 / 文生视频 / 图生视频（自带音轨）."""

import os, sys, json, time, argparse, base64
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError

KEY = os.environ.get("AGNES_API_KEY")
BASE = os.environ.get("AGNES_BASE_URL", "https://apihub.agnes-ai.com/v1")


def _req(method, path, body=None):
    url = f"{BASE}{path}"
    data = json.dumps(body).encode() if body else None
    req = Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {KEY}")
    req.add_header("Content-Type", "application/json")
    try:
        with urlopen(req) as resp:
            return json.loads(resp.read())
    except HTTPError as e:
        return json.loads(e.read())


# ─── 📷 图片生成 ────────────────────────────────────

def image_generate(prompt, size="1024x1024", model="agnes-image-2.1-flash", image_url=None):
    """文生图 / 图编辑。
    - image_url=None → 纯文生图
    - image_url 传入 → 图生图/编辑
    """
    body = {
        "model": model,
        "prompt": prompt,
        "size": size,
    }
    if image_url:
        body["extra_body"] = {
            "tags": ["img2img"],
            "image": [image_url],
            "response_format": "url",
        }
    result = _req("POST", "/images/generations", body)
    return result.get("data", [{}])[0].get("url", str(result))


def image_from_file(prompt, filepath, model="agnes-image-2.0-flash"):
    """上传本地图片做图编辑。先把图片转 base64 data URL。"""
    path = Path(filepath)
    if not path.exists():
        return f"文件不存在: {filepath}"
    ext = path.suffix.lower().lstrip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png", "webp": "webp"}.get(ext, "png")
    b64 = base64.b64encode(path.read_bytes()).decode()
    data_url = f"data:image/{mime};base64,{b64}"
    return image_generate(prompt, model=model, image_url=data_url)


# ─── 🎬 视频生成 ────────────────────────────────────

def video_generate(prompt, width=1152, height=768, num_frames=121, frame_rate=24,
                   model="agnes-video-v2.0", image_url=None):
    """文生视频 / 图生视频（自带音轨）。
    - image_url=None → 纯文生视频
    - image_url 传入 → 图生视频
    - num_frames ≤ 441 且 = 8n+1，合法值: 81,121,161,201,241,281,321,361,401,441
    """
    body = {
        "model": model,
        "prompt": prompt,
        "width": width,
        "height": height,
        "num_frames": num_frames,
        "frame_rate": frame_rate,
    }
    if image_url:
        body["image_url"] = image_url
    return _req("POST", "/videos", body)


def video_from_file(prompt, filepath, **kwargs):
    """上传本地图片做图生视频。"""
    path = Path(filepath)
    if not path.exists():
        return f"文件不存在: {filepath}"
    ext = path.suffix.lower().lstrip(".")
    mime = {"jpg": "jpeg", "jpeg": "jpeg", "png": "png"}.get(ext, "jpeg")
    b64 = base64.b64encode(path.read_bytes()).decode()
    data_url = f"data:image/{mime};base64,{b64}"
    return video_generate(prompt, image_url=data_url, **kwargs)


def video_status(task_id):
    """查询视频任务进度。"""
    return _req("GET", f"/videos/{task_id}")


def video_wait(task_id, poll_interval=5, timeout=600):
    """提交视频任务后轮询等待完成，返回视频 URL。"""
    start = time.time()
    while time.time() - start < timeout:
        data = video_status(task_id)
        status = data.get("status")
        print(f"  [{status}] progress: {data.get('progress', 0)}%", file=sys.stderr)
        if status == "completed":
            url = data.get("video_url") or data.get("remixed_from_video_id")
            return url
        elif status == "failed":
            return f"失败: {data.get('error', '未知错误')}"
        time.sleep(poll_interval)
    return f"超时（{timeout}s），task_id={task_id}"



# ─── CLI ──────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(description="Agnes AI API")
    sub = parser.add_subparsers(dest="cmd")

    # 图片
    p_img = sub.add_parser("image", help="文生图/图编辑")
    p_img.add_argument("prompt")
    p_img.add_argument("--file", "-f", help="图编辑模式：本地图片路径")
    p_img.add_argument("--url", "-u", help="图编辑模式：图片 URL")
    p_img.add_argument("--size", default="1024x1024")
    p_img.add_argument("--model", default="agnes-image-2.1-flash")

    # 视频
    p_vid = sub.add_parser("video", help="文生视频/图生视频")
    p_vid.add_argument("prompt")
    p_vid.add_argument("--file", "-f", help="图生视频：本地图片")
    p_vid.add_argument("--url", "-u", help="图生视频：图片 URL")
    p_vid.add_argument("--width", type=int, default=1152)
    p_vid.add_argument("--height", type=int, default=768)
    p_vid.add_argument("--frames", type=int, default=121)
    p_vid.add_argument("--fps", type=int, default=24)
    p_vid.add_argument("--wait", "-w", action="store_true", help="等待视频完成")

    # 视频状态
    p_stat = sub.add_parser("status", help="查询视频任务")
    p_stat.add_argument("task_id")
    p_stat.add_argument("--wait", "-w", action="store_true")

    args = parser.parse_args()

    if not KEY:
        print("请设置 AGNES_API_KEY 环境变量", file=sys.stderr)
        sys.exit(1)

    if args.cmd == "image":
        if args.file:
            print(image_from_file(args.prompt, args.file, args.model))
        elif args.url:
            print(image_generate(args.prompt, args.size, args.model, args.url))
        else:
            print(image_generate(args.prompt, args.size, args.model))

    elif args.cmd == "video":
        if args.file:
            result = video_from_file(args.prompt, args.file,
                                     width=args.width, height=args.height,
                                     num_frames=args.frames, frame_rate=args.fps)
        elif args.url:
            result = video_generate(args.prompt, width=args.width, height=args.height,
                                    num_frames=args.frames, frame_rate=args.fps,
                                    image_url=args.url)
        else:
            result = video_generate(args.prompt, width=args.width, height=args.height,
                                    num_frames=args.frames, frame_rate=args.fps)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        if args.wait:
            task_id = result.get("task_id")
            if task_id:
                url = video_wait(task_id)
                print(f"\n视频地址: {url}")

    elif args.cmd == "status":
        if args.wait:
            print(video_wait(args.task_id))
        else:
            print(json.dumps(video_status(args.task_id), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
