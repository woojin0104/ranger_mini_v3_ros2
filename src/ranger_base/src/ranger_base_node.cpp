// Modified for Ranger Mini V3.0. See THIRD_PARTY.md for the changes.
/**
* @file ranger_base_node.cpp
* @date 2021-04-20
* @brief
*
# @copyright Copyright (c) 2021 AgileX Robotics
* @copyright Copyright (c) 2023 Weston Robot Pte. Ltd.
*/

#include "ranger_base/ranger_messenger.hpp"
#include <iostream>
int main(int argc, char** argv) {
  rclcpp::init(argc, argv);
  try {
    auto node = rclcpp::Node::make_shared("ranger_base_node");
    westonrobot::RangerROSMessenger messenger(node);
    messenger.Run();
  } catch (const std::exception &e) {
    std::cerr << e.what() << std::endl;
    if (rclcpp::ok()) rclcpp::shutdown();
    return 1;
  }
  if (rclcpp::ok()) rclcpp::shutdown();
  return 0;
}
