# YDLIDAR TG15 - ROS 2 Humble Setup Guide

## Workspace Structure

```
~/ydlidar_tg15/
├── src/
│   ├── ydlidar_ros2_driver/   # SDK driver
│   └── ydlidar_tg15/          # Package สำหรับ TG15
│       ├── config/
│       │   └── tg15_params.yaml
│       └── launch/
│           └── ydlidar_tg15.launch.py
├── build/
├── install/
└── log/
```

---

## 1. Dependencies

### ROS 2 Humble
```bash
sudo apt install ros-humble-pointcloud-to-laserscan
```

### YDLIDAR SDK
ติดตั้งจาก source ก่อน build workspace:
```bash
# ตรวจสอบว่ามี SDK แล้ว
ls /usr/local/include/core/common/ydlidar_def.h
```

---

## 2. Build

```bash
cd ~/ydlidar_tg15
source /opt/ros/humble/setup.bash
colcon build --symlink-install
source install/setup.bash
```

---

## 3. Problems Fixed

### 3.1 declare_parameter ไม่มี default value (ROS 2 Humble)
ไฟล์: `src/ydlidar_ros2_driver/src/ydlidar_ros2_driver_node.cpp`

ROS 2 Humble ไม่รองรับ `declare_parameter("name")` แบบไม่มี default value
ต้องแก้ทุก call เป็น:
```cpp
// เดิม (ใช้ได้ใน Foxy/Galactic)
node->declare_parameter("port");

// แก้เป็น (Humble)
node->declare_parameter("port", str_optvalue);
```
แก้ทั้งหมด 26 จุด

### 3.2 lidar_type ผิด
ไฟล์: `src/ydlidar_tg15/config/tg15_params.yaml`

TG15 เป็น TOF lidar ค่าใน SDK:
```
TYPE_TOF     = 0  // TG series  <-- ถูกต้อง
TYPE_TRIANGLE = 1  // X/G series <-- ผิด
TYPE_TOF_NET  = 2  // T series
TYPE_GS       = 3  // GS series
```
แก้เป็น `lidar_type: 0`

### 3.3 launch file ชื่อผิด
เปลี่ยนชื่อจาก `tg15_launch.py` เป็น `ydlidar_tg15.launch.py`

### 3.4 static_transform_publisher format เก่า
แก้ arguments เป็น format ใหม่:
```python
# เดิม (deprecated)
arguments=['0', '0', '0.1', '0', '0', '0', 'base_link', 'laser_frame']

# ใหม่
arguments=['--x', '0', '--y', '0', '--z', '0.1',
           '--roll', '0', '--pitch', '0', '--yaw', '0',
           '--frame-id', 'base_link', '--child-frame-id', 'laser_frame']
```

### 3.5 RViz2 QoS Mismatch
Driver publish `/scan` ด้วย **BEST_EFFORT**
ต้องตั้งค่า RViz2: LaserScan → Reliability Policy → **Best Effort**

---

## 4. Config Parameters (tg15_params.yaml)

```yaml
ydlidar_ros2_driver_node:
  ros__parameters:
    port: /dev/ttyUSB0
    baudrate: 512000
    lidar_type: 0         # TYPE_TOF (TG series)
    device_type: 0        # YDLIDAR_TYPE_SERIAL
    sample_rate: 20
    abnormal_check_count: 4
    fixed_resolution: false
    reversion: false
    inverted: false
    auto_reconnect: true
    isSingleChannel: false
    intensity: false
    intensity_bit: 0
    support_motor_dtr: false
    angle_max: 180.0
    angle_min: -180.0
    range_max: 30.0
    range_min: 0.05
    frequency: 10.0
    invalid_range_is_inf: false
    frame_id: laser_frame
```

---

## 5. TF Tree

```
map
 └── base_link
      └── laser_frame  (z = 0.1m)
```

เพิ่มใน launch file เพื่อให้ RViz2 visualize ได้

---

## 6. Run

**Terminal 1 - LiDAR:**
```bash
source /opt/ros/humble/setup.bash
source ~/ydlidar_tg15/install/setup.bash
ros2 launch ydlidar_tg15 ydlidar_tg15.launch.py
```

**Terminal 2 - RViz2:**
```bash
source /opt/ros/humble/setup.bash
rviz2
```

RViz2 Settings:
- Fixed Frame: `map`
- Add → LaserScan → Topic: `/scan` → Reliability: `Best Effort`

---

## 7. Topics

| Topic | Type | หมายเหตุ |
|---|---|---|
| `/scan` | sensor_msgs/LaserScan | QoS: BEST_EFFORT |
| `/scan_cloud` | sensor_msgs/PointCloud2 | แปลงจาก LaserScan |
| `/tf_static` | tf2_msgs/TFMessage | map→base_link→laser_frame |

---

## 8. Device Info

- Model: TG15
- Firmware: 1.6 / Hardware: 1
- Serial: 2020061200010279
- Sample Rate: 20K
- Scan Frequency: 10Hz
- Fixed Size: 2030 points/scan
- Port: /dev/ttyUSB0 @ 512000 baud

---

## 9. YDLIDAR SDK Installation (from source)

ต้องติดตั้ง SDK ก่อน build workspace:

```bash
git clone https://github.com/YDLIDAR/YDLidar-SDK.git
cd YDLidar-SDK && mkdir build && cd build
cmake ..
make -j$(nproc)
sudo make install
```

ตรวจสอบว่าติดตั้งสำเร็จ:

```bash
ls /usr/local/include/core/common/ydlidar_def.h
```
