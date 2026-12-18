#!/usr/bin/env bash
set -eo pipefail
cd "$(dirname "$0")"
source /opt/ros/humble/setup.bash
colcon build --base-paths src --executor sequential --cmake-args -DBUILD_TESTING=OFF
