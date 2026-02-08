import os
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_vesc_teleop',
            executable='joy_to_ackermann',
            name='joy_manager'
        ),
        Node(
            package='vesc_ackermann',
            executable='ackermann_to_vesc_node',
            name='ackermann_to_vesc_node',
            parameters=[{
                'speed_to_erpm_gain': 10000.0,
                'speed_to_erpm_offset': 0.0,
                'steering_angle_to_servo_gain': 1.0, 
                'steering_angle_to_servo_offset': 0.53 
            }]
        ),
        Node(
            package='vesc_driver',
            executable='vesc_driver_node',
            name='vesc_driver_node',
            parameters=[{
                'port': '/dev/ttyACM0',
                'baudrate': 115200,
                'speed_min': -20000.0,
                'speed_max': 20000.0,
                'servo_min': 0.15,
                'servo_max': 0.85
            }]
        )
    ])
