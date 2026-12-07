# SimpleLeRobot

Simplified interfaces and wrapper scripts for LeRobot, designed to streamline development and usage.

`so101.py` 为 SO-101 主从机械臂提供交互菜单，可在同一终端完成校准、遥操作、摄像头查找和数据集录制。原版 LeRobot 文档见 [lerobot.md](lerobot.md)。

## 安装与启动

在仓库根目录打开终端，激活 LeRobot 的 Python 环境。如果当前环境尚未安装本仓库及 SO-101 所需的 Feetech 依赖，运行：

```bash
python -m pip install -e ".[feetech]"
```

打开 [so101.py](so101.py)，按实际接线修改文件顶部的配置：

| 配置 | 默认值 | 用途 |
| --- | --- | --- |
| `LEADER_PORT` | `COM22` | 主臂串口 |
| `FOLLOWER_PORT` | `COM24` | 从臂串口 |
| `HANDEYE_CAMERA` | `0` | 手眼摄像头编号 |
| `FRONT_CAMERA` | `1` | 正面摄像头编号 |

启动菜单：

```bash
python so101.py
```

## 菜单选项

| 编号 | 操作 |
| --- | --- |
| 1 | 校准主臂 |
| 2 | 校准从臂 |
| 3 | 遥操作（不带视觉） |
| 4 | 查找 OpenCV 摄像头编号 |
| 5 | 遥操作（带视觉），显示两路摄像头画面 |
| 6 | 录制数据集，同时显示两路摄像头画面 |
| 0 | 退出菜单 |

首次使用时，先选 **1** 和 **2** 分别校准主臂和从臂，再用 **3** 验证遥操作。使用视觉前，可用 **4** 查找摄像头编号，修改脚本顶部配置后重启菜单。脚本将两路摄像头均配置为 `640 × 480`、`30 FPS`。

## 录制数据集

选择 **6** 后，依次输入用户名、录制轮数和录制文件夹名。用户名留空会返回菜单。录制轮数默认为 `20`，文件夹名默认为 `demo`。例如输入用户名 `jinfang` 并采用默认文件夹名时，数据集会保存到 `HF_LEROBOT_HOME/jinfang/demo`。保存目录已存在时，菜单会提示更换文件夹名。

录制任务描述默认为 `Grab the screwdriver`，可在 [so101.py](so101.py) 中修改 `--dataset.single_task`。数据集保存在本地，脚本关闭了自动上传 Hugging Face Hub。录制时按 **Esc** 可结束录制。
