# Source provenance · 2026-12-18

This independent Korean installation guide and V3 package are maintained separately from AgileX.

## Upstream code

- [agilexrobotics/ranger_ros2 · humble · 30acf91](https://github.com/agilexrobotics/ranger_ros2/tree/30acf919fd733c0f81a7596675bd41733dc83c47) · BSD-3-Clause, see [LICENSE](LICENSE). The three ROS packages retain the original C++, headers, messages, V3 launch files, package manifests, CMake definitions and CAN scripts. Other launch files, including the generic XML launcher, are omitted. The upstream robot model selector remains in the shared code.
- [agilexrobotics/ugv_sdk · main · f2704ea](https://github.com/agilexrobotics/ugv_sdk/tree/f2704eacdc90357078cd93ec60aae08bb4baab35) · Apache-2.0 per the upstream LICENSE, reproduced in [src/ugv_sdk/LICENSE](src/ugv_sdk/LICENSE). The upstream package metadata lists BSD. Original source headers are retained. Only the Ranger API, SocketCAN, protocol V2, shared headers and CMake config template needed for the V3 driver are packaged. The protocol version and robot model number are distinct.
- The SDK CMake build definition and package.xml are local build metadata. They select the unmodified source files for a standalone colcon build. The helpers, tests and documentation are local additions. The original model handling, ROS interfaces and control behavior are preserved. No local velocity filter, command watchdog, control permission gate or network overrides are added.
- [tests/upstream.json](tests/upstream.json) records the Git blob IDs of the included upstream files. Run `python3 -B -m unittest discover -s tests` to check the source snapshot. Tests do not connect to a robot.

## Guides and images

The Korean guides are independent adaptations. The original source code licenses do not cover third-party images. Credits and links are included in both guides. All images belong to their respective owners.

- AgileX Robotics, [RANGER MINI 3.0 User Manual, v1.0.1](https://download.westonrobot.net/robot/ranger-mini-v3/ranger-mini-v3-user-manual-en-v1.0.1.pdf), pp. 2, 8, 10–12, 15–16.
- Weston Robot, [Robot Base Control](https://docs.westonrobot.com/guides/agilex/ugv_base_control/), USB–CAN adapter example.
- Jeremy Morgan, [Linux LS Command](https://www.jeremymorgan.com/linux/commands/linux-ls-command/), Ubuntu terminal screenshot.
- [ROS 2 Humble installation](https://docs.ros.org/en/humble/Installation/Ubuntu-Install-Debs.html), [teleop_twist_keyboard](https://index.ros.org/p/teleop_twist_keyboard/), [Navigation2 transforms](https://docs.nav2.org/rolling/configuration_and_development/first_time_robot_setup_guide/transformation/setup_transforms/).
