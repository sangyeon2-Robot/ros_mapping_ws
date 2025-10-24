from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
import os
from ament_index_python.packages import get_package_share_directory


def generate_launch_description():
    pkg_share = get_package_share_directory('ros_mapping')

    # 파일 경로
    urdf_file = os.path.join(pkg_share, 'urdf', 'mapping_cartographer.urdf')
    use_sim_time = LaunchConfiguration('use_sim_time', default='false')

    ydlidar_yaml = '/home/sss/ros_ws/src/ydlidar_ros2_driver/params/ydlidar.yaml'

    return LaunchDescription([

        # ---------- 파라미터 ----------
        DeclareLaunchArgument(
            'use_sim_time',
            default_value='false',
            description='Use simulation (Gazebo) clock if true'
        ),

        # ---------- 로봇 URDF 퍼블리셔 ----------
        Node(
            package='robot_state_publisher',
            executable='robot_state_publisher',
            name='robot_state_publisher',
            output='screen',
            parameters=[{'use_sim_time': use_sim_time}],
            arguments=[urdf_file],
        ),

        # ---------- LiDAR 드라이버 (예: YDLIDAR) ----------
        Node(
            package='ydlidar_ros2_driver',
            executable='ydlidar_ros2_driver_node',
            name='ydlidar_ros2_driver_node',
            output='screen',
            parameters=[ydlidar_yaml],
        ),

         Node(
            package='rviz2',
            executable='rviz2',
            name='rviz2',
            output='screen',
            arguments=['-d', os.path.join(pkg_share, 'config', 'mapping_view.rviz')],  # ★ rviz 설정 파일 로드
        ),

        # 🚫 카토그래퍼 노드는 실행하지 않음
    ])
