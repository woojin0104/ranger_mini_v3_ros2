# In each new local Bash terminal: source ~/ranger_mini_v3_ros2/env.bash
_v3_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
if [[ ! -f "$_v3_root/install/setup.bash" ]]; then
  echo "먼저 bash build.sh 명령을 실행하세요." >&2
  return 1
fi
source /opt/ros/humble/setup.bash || return 1
source "$_v3_root/install/local_setup.bash" || return 1
export ROS_LOCALHOST_ONLY=1 ROS_DOMAIN_ID=37
unset _v3_root
echo "Humble | localhost | ROS_DOMAIN_ID=37"
