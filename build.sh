#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")"
if [[ ! -f /opt/ros/humble/setup.bash ]]; then
  echo "ROS 2 Humble 설치 후 다시 시도하세요." >&2
  exit 1
fi
if [[ -n "$ROS_DISTRO" && "$ROS_DISTRO" != humble ]]; then
  echo "다른 ROS 환경이 로드되어 있습니다. 새 Bash 터미널에서 시작하세요." >&2
  exit 1
fi
source /opt/ros/humble/setup.bash
export CMAKE_BUILD_PARALLEL_LEVEL=2
colcon build --base-paths src --executor sequential --cmake-args -DBUILD_TESTING=OFF
source install/setup.bash
for pkg in ranger_msgs ranger_base ranger_bringup; do
  path="$(ros2 pkg prefix "$pkg")"
  [[ "$path" == "$PWD/install/"* ]] || { echo "기존 패키지와 충돌: $path"; exit 1; }
done
ros2 launch ranger_bringup ranger_mini_v3.launch.py --show-args
echo "V3 BUILD OK"
