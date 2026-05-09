import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    params_file = os.path.join(
        get_package_share_directory('ydlidar_tg15'),
        'config',
        'tg15_params.yaml'
    )

    port_arg = DeclareLaunchArgument(
        'port',
        default_value='/dev/ttyUSB0',
        description='Serial port for YDLidar TG15'
    )

    frame_id_arg = DeclareLaunchArgument(
        'frame_id',
        default_value='laser_frame',
        description='TF frame id for laser scan'
    )

    ydlidar_node = Node(
        package='ydlidar_ros2_driver',
        executable='ydlidar_ros2_driver_node',
        name='ydlidar_ros2_driver_node',
        output='screen',
        parameters=[
            params_file,
            {
                'port': LaunchConfiguration('port'),
                'frame_id': LaunchConfiguration('frame_id'),
            }
        ],
        remappings=[
            ('/scan', '/scan'),
        ]
    )

    # Convert LaserScan -> PointCloud2
    laserscan_to_pointcloud_node = Node(
        package='pointcloud_to_laserscan',
        executable='laserscan_to_pointcloud_node',
        name='laserscan_to_pointcloud',
        output='screen',
        parameters=[{
            'target_frame': LaunchConfiguration('frame_id'),
            'transform_tolerance': 0.01,
        }],
        remappings=[
            ('scan_in', '/scan'),
            ('cloud', '/scan_cloud'),
        ]
    )

    # Static TF: map -> base_link
    map_to_base_link = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='map_to_base_link',
        arguments=['--x', '0', '--y', '0', '--z', '0',
                   '--roll', '0', '--pitch', '0', '--yaw', '0',
                   '--frame-id', 'map', '--child-frame-id', 'base_link'],
        output='screen',
    )

    # Static TF: base_link -> laser_frame
    base_link_to_laser = Node(
        package='tf2_ros',
        executable='static_transform_publisher',
        name='base_link_to_laser',
        arguments=['--x', '0', '--y', '0', '--z', '0.1',
                   '--roll', '0', '--pitch', '0', '--yaw', '0',
                   '--frame-id', 'base_link', '--child-frame-id', 'laser_frame'],
        output='screen',
    )

    return LaunchDescription([
        port_arg,
        frame_id_arg,
        map_to_base_link,
        base_link_to_laser,
        ydlidar_node,
        laserscan_to_pointcloud_node,
    ])
