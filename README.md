# YDLIDAR TG15 - ROS 2 Humble

ROS 2 Humble driver for YDLidar TG15 LiDAR sensor.

Includes:
- `ydlidar_ros2_driver` — SDK driver (patched for ROS 2 Humble)
- `ydlidar_tg15` — Launch, config, and TF setup for TG15

## Requirements

- Ubuntu 22.04
- ROS 2 Humble
- YDLidar TG15 connected via USB (`/dev/ttyUSB0`)

## Quick Start

### 1. Clone

```bash
git clone <repo-url> ~/ydlidar_tg15
cd ~/ydlidar_tg15
```

### 2. Install dependencies

```bash
bash install_deps.sh
```

This installs:
- `ros-humble-pointcloud-to-laserscan`
- YDLIDAR SDK (from source)

### 3. Build

```bash
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

### 4. Run

**Terminal 1 — LiDAR driver:**

```bash
source /opt/ros/humble/setup.bash
source ~/ydlidar_tg15/install/setup.bash
ros2 launch ydlidar_tg15 ydlidar_tg15.launch.py
```

**Terminal 2 — RViz2:**

```bash
source /opt/ros/humble/setup.bash
rviz2
```

RViz2 settings:

- Fixed Frame: `map`
- Add → LaserScan → Topic: `/scan` → Reliability Policy: **Best Effort**

## Topics

| Topic | Type | Note |
|---|---|---|
| `/scan` | sensor_msgs/LaserScan | QoS: BEST_EFFORT |
| `/scan_cloud` | sensor_msgs/PointCloud2 | Converted from LaserScan |
| `/tf_static` | tf2_msgs/TFMessage | map → base_link → laser_frame |

## TF Tree

```
map
 └── base_link
      └── laser_frame  (z = 0.1m)
```

## Device Info

| Parameter | Value |
|---|---|
| Model | TG15 |
| Port | /dev/ttyUSB0 |
| Baudrate | 512000 |
| Sample Rate | 20K |
| Scan Frequency | 10Hz |
| Points/scan | 2030 |

## Preview

![RViz2 LaserScan](https://github.com/user-attachments/assets/c20d0e47-fdc5-484f-9836-8afe78ab7cc2)

![RViz2 LaserScan View](https://github.com/user-attachments/assets/acc9c09d-5325-4c25-ac73-5a75f3feb0da)

## Notes

- Checksum errors at startup (~1s) are normal — SDK auto-detects intensity bit
- See `SETUP.md` for full troubleshooting and config details
