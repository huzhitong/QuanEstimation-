"""Read-only startup checks for the desktop teaching launcher; stdlib only."""

import json
import os
from pathlib import Path
import socket
import sys
from urllib.request import ProxyHandler, Request, build_opener


ROOT = Path(os.environ["QE_TEACHING_ROOT"])
URL = "http://127.0.0.1:8001/"
HEALTH_URL = "http://127.0.0.1:8001/api/teaching/health"


def main():
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")

    print("=" * 66)
    print("  QuanEstimation 教学版 · 启动命令窗口")
    print("=" * 66)
    print(f"项目位置：{ROOT}")
    print("Python 和 Julia 已包含在项目中，无需另外安装软件或插件。")
    print()

    required = [
        ".venv/Scripts/python.exe",
        "julia-1.11.9/bin/julia.exe",
        "julia-project/Project.toml",
        "configure_environment.bat",
        "start.bat",
        "src/main.py",
        "src/teaching.html",
    ]
    missing = [name for name in required if not (ROOT / name).is_file()]
    if missing:
        print("缺少以下项目文件：")
        for name in missing:
            print(f"  {name}")
        print("请保留此窗口，将提示发给我。")
        return 1

    print("[通过] 启动脚本、教学页面、Python 和 Julia 文件均已找到。")
    if "--check-only" in sys.argv[1:]:
        print("[通过] 启动入口检查完成。本次没有启动或停止任何服务。")
        return 0

    opener = build_opener(ProxyHandler({}))
    try:
        with opener.open(Request(HEALTH_URL), timeout=3) as response:
            health = json.load(response)
        healthy = (
            health.get("status") == "ok"
            and health.get("module") == "single-qubit phase teaching"
            and health.get("research_path") == "/research"
        )
    except (OSError, ValueError):
        healthy = False

    if healthy:
        print()
        print("[已就绪] 教学系统已经在运行，无需重复启动。")
        print("请双击桌面文件夹里的“2-打开教学网页”，或在浏览器地址栏输入：")
        print(f"  {URL}")
        print()
        print("本窗口只检查了已有服务；关闭本窗口不会停止已有服务。")
        print("以后重启电脑后，仍然双击“1-启动教学系统”即可。")
        return 0

    try:
        with socket.create_connection(("127.0.0.1", 8001), timeout=2):
            occupied = True
    except OSError:
        occupied = False

    if occupied:
        print()
        print("[请稍候] 8001 端口已有程序使用，但教学系统暂时未就绪。")
        print("如果刚刚打开过另一个启动窗口，请等它显示 Application startup complete。")
        print("若长时间仍无法打开网页，请保留命令窗口，将提示发给我。")
        print("本入口不会停止或替换已有程序。")
        return 1

    print()
    print("[正在启动] 下方会显示后台运行日志，请保留此命令窗口。")
    print("首次启动可能需要较长时间，请等到出现以下两条提示：")
    print("  Application startup complete")
    print("  Uvicorn running on http://127.0.0.1:8001")
    print()
    print("然后双击“2-打开教学网页”，或在浏览器地址栏输入：")
    print(f"  {URL}")
    print("使用期间不要关闭此窗口；结束使用时可关闭窗口停止本次服务。")
    print("如果出现报错，请保留窗口，将报错内容发给我。")
    print("=" * 66, flush=True)
    return 10


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except KeyboardInterrupt:
        print("\n已取消启动。")
        raise SystemExit(1)
