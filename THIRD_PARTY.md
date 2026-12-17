# Sources and changes

This is an independent field setup kit for Ranger Mini 3.0. It is not a manufacturer release.

- [agilexrobotics/ranger_ros2, humble](https://github.com/agilexrobotics/ranger_ros2/tree/a18f7c02aba53304f2bab98097d8570f6f13de5e) · BSD-3-Clause. See LICENSE. The source files retain the original notices.
- [agilexrobotics/ugv_sdk](https://github.com/agilexrobotics/ugv_sdk/tree/f2704eacdc90357078cd93ec60aae08bb4baab35) · Apache-2.0 per the repository LICENSE, reproduced in src/ugv_sdk/LICENSE. Upstream package.xml lists BSD. Keep the source headers and both license files.
- The wrapper scripts, tests and V3 launch file are distributed with this kit under the root BSD-3-Clause license. The manual and its third-party images are separate from the source-code licenses. Product images and diagrams remain the property of the credited owners.

## Local changes · 2026-12-17

Only the V3 hardware launch and parameters are retained. The driver instantiates the upstream RangerMiniV3Base type directly. The SDK uses a standalone CMake build of the SocketCAN and protocol v2 sources the V3 driver needs. Other vehicle classes, demos, ROS 1 packaging and model launchers are omitted. Shared protocol symbols are retained.

The driver does not write CAN commands or subscribe to /cmd_vel unless enable_motion is true. Command mode requires fresh feedback for nonzero motion, one publisher, valid state, battery range, and no error in the four status bytes documented in the V3 manual. The original uint16 error_code ROS field only covers bytes 4–5. Use the supplied direct CAN check for bytes 4–7. The kit rejects oversized velocity inputs and requests zero on loss of commands. These checks are commissioning aids and cannot replace physical safeguards.

The original MotionState.msg lacks the mode_changing field written by upstream ranger_messenger.cpp. We use the SDK flag internally, preserve the message fields and correct the enumerated RC and park modes. Feedback now times out, startup state is zero-initialized and BMS state of charge is expressed as a fraction. Asynchronous CAN writes retain their frame until completion. Receive errors do not self-join the I/O thread. The ROS node uses normal rclcpp shutdown.

## References for figures

- AgileX Robotics, [RANGER MINI 3.0 User Manual, v1.0.1](https://download.westonrobot.net/robot/ranger-mini-v3/ranger-mini-v3-user-manual-en-v1.0.1.pdf), pp. 2, 8, 10–12, 15–16.
- Weston Robot, [Robot Base Control](https://docs.westonrobot.com/guides/agilex/ugv_base_control/), USB–CAN adapter example.
- Jeremy Morgan, [Linux LS Command](https://www.jeremymorgan.com/linux/commands/linux-ls-command/), Ubuntu terminal screenshot (unchanged).
