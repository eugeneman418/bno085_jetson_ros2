import os
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    config_file = os.path.join(
        get_package_share_directory('bno085_jetson_ros2'),
        'config',
        'config.yaml'
    )

    return LaunchDescription([
        DeclareLaunchArgument('config_file', default_value=config_file, description='Path to config file'),
        
        Node(
            package='bno085_jetson_ros2',
            executable='bno085_publisher',
            name='bno085_publisher',
            output='screen',
            parameters=[config_file],  # Pass config.yaml as a parameter
            remappings=[('/bno085_data', '/bno085_data')],
        ),
    ])

