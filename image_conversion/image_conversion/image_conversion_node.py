#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from std_srvs.srv import SetBool
from cv_bridge import CvBridge
import cv2

class ImageConversion(Node):
    def __init__(self):
        super().__init__('image_conversion')

        # Parameters
        self.declare_parameter('input_topic', '/image_raw')
        self.declare_parameter('output_topic', '/converted_image')
        self.input_topic = self.get_parameter('input_topic').get_parameter_value().string_value
        self.output_topic = self.get_parameter('output_topic').get_parameter_value().string_value

        # Mode: True = grayscale, False = color
        self.mode = True  

        # CvBridge
        self.bridge = CvBridge()

        # Subscriber
        self.subscription = self.create_subscription(
            Image,
            self.input_topic,
            self.listener_callback,
            10
        )

        # Publisher
        self.publisher = self.create_publisher(
            Image,
            self.output_topic,
            10
        )

        # Service to switch mode
        self.srv = self.create_service(
            SetBool,
            'set_mode',
            self.set_mode_callback
        )

        self.get_logger().info(f"Subscribed to: {self.input_topic}")
        self.get_logger().info(f"Publishing to: {self.output_topic}")
        self.get_logger().info(f"Service 'set_mode' ready. True=Grayscale, False=Color")

    def listener_callback(self, msg):
        # Convert ROS Image to OpenCV Image
        cv_image = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

        if self.mode:
            # Convert to grayscale
            cv_image = cv2.cvtColor(cv_image, cv2.COLOR_BGR2GRAY)
            cv_image = cv2.cvtColor(cv_image, cv2.COLOR_GRAY2BGR)  # convert back to BGR for publishing

        # Convert back to ROS Image and publish
        output_msg = self.bridge.cv2_to_imgmsg(cv_image, encoding='bgr8')
        self.publisher.publish(output_msg)

    def set_mode_callback(self, request, response):
        self.mode = request.data
        response.success = True
        response.message = f"Mode changed to {'Grayscale' if self.mode else 'Color'}"
        self.get_logger().info(response.message)
        return response

def main(args=None):
    rclpy.init(args=args)
    node = ImageConversion()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

