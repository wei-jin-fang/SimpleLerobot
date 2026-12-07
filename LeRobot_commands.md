# LeRobot SO101 常用命令

## 1. 主臂校准（Leader）

```bash
lerobot-calibrate --teleop.type=so101_leader --teleop.port=COM22 --teleop.id=my_awesome_leader_arm
```

## 2. 从臂校准（Follower）

```bash
lerobot-calibrate --robot.type=so101_follower --robot.port=COM24 --robot.id=my_awesome_follower_arm
```

## 3. 遥操作（不带视觉）

```bash
python -m lerobot.teleoperate --robot.type=so101_follower --robot.port=COM24 --robot.id=my_awesome_follower_arm --teleop.type=so101_leader --teleop.port=COM22 --teleop.id=my_awesome_leader_arm
```

## 4. 查找摄像头 ID

```bash
lerobot-find-cameras opencv
```

## 5. 遥操作（带视觉）

```bash
python -m lerobot.teleoperate --robot.type=so101_follower --robot.port=COM24 --robot.id=my_awesome_follower_arm --robot.cameras="{ fixed: {type: opencv, index_or_path: 1, width: 640, height: 480, fps: 30}, handeye: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}}" --teleop.type=so101_leader --teleop.port=COM22 --teleop.id=my_awesome_leader_arm --display_data=true
```

## 6. 数据采集（Record）

```bash
python -m lerobot.record --robot.type=so101_follower --robot.port=COM24 --robot.id=my_awesome_follower_arm --robot.cameras="{ handeye: {type: opencv, index_or_path: 0, width: 640, height: 480, fps: 30}, front: {type: opencv, index_or_path: 1, width: 640, height: 480, fps: 30}}" --teleop.type=so101_leader --teleop.port=COM22 --teleop.id=my_awesome_leader_arm --display_data=true --dataset.repo_id=${HF_USER}/demo --dataset.num_episodes=20 --dataset.single_task="Grab the screwdriver" --dataset.push_to_hub=false
```

## 注意事项

- `COM22` 为主臂串口，`COM24` 为从臂串口，请按实际设备修改。Linux 下使用实际的 `/dev/ttyACM*` 或 `/dev/ttyUSB*` 等设备路径。
- `${HF_USER}` 可直接替换为自己的英文用户名，例如 `jinfang/demo`（即将整个 `${HF_USER}/demo` 替换为 `jinfang/demo`）。
- 原命令中带视觉遥操作的固定摄像头名称为 `fixed`，数据采集时为 `front`，此处保留原始命名。
- 数据采集前，应先熟练控制机械臂完成抓取动作。
