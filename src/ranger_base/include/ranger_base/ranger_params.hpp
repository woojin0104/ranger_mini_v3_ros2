// Modified for Ranger Mini V3.0. See THIRD_PARTY.md for the changes.
/**
 * @file ranger_params.hpp
 * @date 2021-04-20
 * @brief 
 * 
 # @copyright Copyright (c) 2021 AgileX Robotics
 * @copyright Copyright (c) 2023 Weston Robot Pte. Ltd.
 */

#ifndef RANGER_PARAMS_HPP
#define RANGER_PARAMS_HPP

namespace westonrobot {
struct RangerMiniV3Params {
  static constexpr double track =
      0.37;  // in meter (left & right wheel distance)
  static constexpr double wheelbase =
      0.494;  // in meter (front & rear wheel distance)

  static constexpr double max_linear_speed = 2.0;      // in m/s
  static constexpr double max_angular_speed = 3.259;  // in rad/s
  static constexpr double max_speed_cmd = 10.0;        // in rad/s

  static constexpr double max_steer_angle_central = 0.4782;  //~= 27.40 degree
  static constexpr double max_steer_angle_ackermann = 0.6981;
  static constexpr double max_steer_angle_parallel = 1.570;     // 180 degree
  static constexpr double max_round_angle = 0.935671;
  static constexpr double min_turn_radius = 0.47644;  // dual ackermann mode
};

}  // namespace westonrobot

#endif  // RANGER_PARAMS_HPP
