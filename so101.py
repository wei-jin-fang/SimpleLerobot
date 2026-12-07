"""在已激活的 LeRobot 环境中运行 python so101.py。"""

import importlib.util
import json
import signal
import subprocess
import sys
from pathlib import Path, PureWindowsPath

# 串口或摄像头编号变化时，在这里修改。
LEADER_PORT = "COM22"
FOLLOWER_PORT = "COM24"
HANDEYE_CAMERA = 0
FRONT_CAMERA = 1

LEADER_ARGS = (
    "--teleop.type=so101_leader",
    f"--teleop.port={LEADER_PORT}",
    "--teleop.id=my_awesome_leader_arm",
)
FOLLOWER_ARGS = (
    "--robot.type=so101_follower",
    f"--robot.port={FOLLOWER_PORT}",
    "--robot.id=my_awesome_follower_arm",
)


def camera_arg(**indices):
    settings = {"type": "opencv", "width": 640, "height": 480, "fps": 30}
    cameras = {name: dict(settings, index_or_path=index) for name, index in indices.items()}
    return f"--robot.cameras={json.dumps(cameras)}"


OPERATIONS = {
    "1": ("主臂校准", ("lerobot.calibrate", *LEADER_ARGS)),
    "2": ("从臂校准", ("lerobot.calibrate", *FOLLOWER_ARGS)),
    "3": ("遥操作（不带视觉）", ("lerobot.teleoperate", *FOLLOWER_ARGS, *LEADER_ARGS)),
    "4": ("查找摄像头编号", ("lerobot.find_cameras", "opencv")),
    "5": (
        "遥操作（带视觉）",
        (
            "lerobot.teleoperate",
            *FOLLOWER_ARGS,
            *LEADER_ARGS,
            camera_arg(fixed=FRONT_CAMERA, handeye=HANDEYE_CAMERA),
            "--display_data=true",
        ),
    ),
    "6": (
        "录制数据集",
        (
            "lerobot.record",
            *FOLLOWER_ARGS,
            *LEADER_ARGS,
            camera_arg(handeye=HANDEYE_CAMERA, front=FRONT_CAMERA),
            "--display_data=true",
            "--dataset.single_task=Grab the screwdriver",
            "--dataset.push_to_hub=false",
        ),
    ),
}


def read_windows_name(prompt: str, label: str) -> str:
    while True:
        name = input(prompt).strip()
        if (
            name.endswith(".")
            or PureWindowsPath(name).is_reserved()
            or any(char in '<>:"/\\|?*' or ord(char) < 32 for char in name)
        ):
            print(f"{label}需能用作 Windows 文件夹名，请重新输入。")
            continue
        return name


def read_episode_count() -> int:
    while True:
        value = input("输入录制轮数（回车使用 20）> ").strip()
        try:
            count = int(value or "20")
        except ValueError:
            count = 0
        if count > 0:
            return count
        print("录制轮数请输入正整数。")


def read_recording_args() -> tuple[str, ...] | None:
    from lerobot.constants import HF_LEROBOT_HOME

    username = read_windows_name("输入用户名（例如 jinfang，留空返回菜单）> ", "用户名")
    if not username:
        return None
    episodes = read_episode_count()

    while True:
        folder = read_windows_name("输入录制文件夹名（回车使用 demo）> ", "录制文件夹名") or "demo"
        if folder.startswith("eval_"):
            print("eval_ 开头的名称用于策略评估，请换一个文件夹名。")
            continue
        dataset_id = f"{username}/{folder}"
        destination = HF_LEROBOT_HOME / dataset_id
        if destination.exists():
            print(f"保存位置已存在，请换一个文件夹名。\n{destination}")
            continue

        print(f"将录制 {episodes} 轮，保存到 {destination}。录制时按 Esc 可结束。")
        return (f"--dataset.repo_id={dataset_id}", f"--dataset.num_episodes={episodes}")


def run_operation(args):
    # 子程序与菜单共用控制台。Ctrl+C 交给子程序，以便它执行自己的退出流程。
    previous_handler = signal.signal(signal.SIGINT, lambda *_: None)
    try:
        return subprocess.run(
            [sys.executable, "-m", *args], cwd=Path(__file__).resolve().parent, check=False
        ).returncode
    finally:
        signal.signal(signal.SIGINT, previous_handler)


def main():
    if importlib.util.find_spec("lerobot") is None:
        print("当前 Python 环境找不到 LeRobot。请激活 lerobot 环境后再运行 python so101.py。")
        return 1

    while True:
        print("\nLeRobot SO-101")
        for number, (label, _) in OPERATIONS.items():
            print(f"  {number}. {label}")
        print("  0. 退出")

        try:
            choice = input("选择操作编号 > ").strip()
            if choice == "0":
                return 0
            if choice not in OPERATIONS:
                print("请输入 0 到 6 之间的编号。")
                continue

            label, args = OPERATIONS[choice]
            if choice == "6":
                recording_args = read_recording_args()
                if recording_args is None:
                    continue
                args = (*args, *recording_args)
        except (EOFError, KeyboardInterrupt):
            print()
            return 0

        print(f"\n正在启动{label}……", flush=True)
        returncode = run_operation(args)
        if returncode:
            print(f"{label}已退出（退出码 {returncode}）。详情见上方输出。")


if __name__ == "__main__":
    raise SystemExit(main())
