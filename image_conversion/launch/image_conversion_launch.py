from launch import LaunchDescription
from launch_ros.actions import Node
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('input_topic', default_value='/image_raw'),
        DeclareLaunchArgument('output_topic', default_value='/converted_image'),

        Node(
            package='usb_cam',
            executable='usb_cam_node_exe',
            name='usb_cam',
            output='screen',
            parameters=[{
                'video_device': '/dev/video0',
                'image_width': 640,
                'image_height': 480,
                'framerate': 30,
                'pixel_format': 'yuyv'  # avoid mjpeg crash
            }]
        ),

        Node(
            package='image_conversion',
            executable='image_conversion_node',
            name='image_conversion_node',
            output='screen',
            parameters=[{
                'input_topic': LaunchConfiguration('input_topic'),
                'output_topic': LaunchConfiguration('output_topic')
            }]
        )
    ])

