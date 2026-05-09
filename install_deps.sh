#!/bin/bash
set -e

echo "=== Installing YDLIDAR TG15 dependencies ==="

# 1. ROS 2 Humble packages
echo "[1/2] Installing ROS 2 packages..."
sudo apt update
sudo apt install -y ros-humble-pointcloud-to-laserscan

# 2. YDLIDAR SDK from source
echo "[2/2] Installing YDLIDAR SDK..."
TMPDIR=$(mktemp -d)
git clone https://github.com/YDLIDAR/YDLidar-SDK.git "$TMPDIR/YDLidar-SDK"
cd "$TMPDIR/YDLidar-SDK"
mkdir build && cd build
cmake ..
make -j$(nproc)
sudo make install
cd ~
rm -rf "$TMPDIR"

echo ""
echo "=== Done! Now build the workspace: ==="
echo "  source /opt/ros/humble/setup.bash"
echo "  colcon build --symlink-install"
echo "  source install/setup.bash"
