"""Ranger Mini 3.0 only. Control is opt-in."""
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration as Arg
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('port_name', default_value='can0'),
        DeclareLaunchArgument('enable_motion', default_value='false', choices=['true', 'false']),
        DeclareLaunchArgument('publish_odom_tf', default_value='false', choices=['true', 'false']),
        Node(package='ranger_base', executable='ranger_base_node', output='screen',
             parameters=[{
                 'port_name': ParameterValue(Arg('port_name'), value_type=str),
                 'robot_model': 'ranger_mini_v3',
                 'enable_motion': ParameterValue(Arg('enable_motion'), value_type=bool),
                 'publish_odom_tf': ParameterValue(Arg('publish_odom_tf'), value_type=bool),
             }]),
    ])
