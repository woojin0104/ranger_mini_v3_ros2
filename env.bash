# Source in Bash. Preserve the user's ROS domain and network settings.
_v3_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
source /opt/ros/humble/setup.bash || return 1
source "$_v3_root/install/local_setup.bash" || return 1
unset _v3_root
