from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_share = get_package_share_directory('ros_mapping')

    # 설정 파일 경로
    carto_config_dir = os.path.join(pkg_share, 'config')
    carto_config_basename = 'cartographer.lua'
    use_sim_time = LaunchConfiguration('use_sim_time', default='false')

    return LaunchDescription([

        # ---------- 파라미터 ----------
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'
        ),

        # ---------- Cartographer SLAM ----------
        Node(
            package='cartographer_ros',
            executable='cartographer_node',
            name='cartographer_node',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time}],
            arguments=[
                '-configuration_directory', carto_config_dir,
                '-configuration_basename', carto_config_basename
            ],
            remappings=[
                ('/scan', '/scan'),
                ('/imu', '/imu'),
                ('/odom', '/odom')
            ],
        ),

        # ---------- Occupancy Grid (지도 퍼블리시) ----------
        Node(
            package='cartographer_ros',
            executable='occupancy_grid_node',
            name='occupancy_grid_node',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time}],
            arguments=[
                '-resolution', '0.05',
                '-publish_period_sec', '1.0'
            ],
        ),
    ])
