# ROS2 Image Conversion

This ROS2 package converts images from a camera topic to grayscale or color based on a service call.  
- Subscribe to camera topic (default `/image_raw`)  
- Publish converted images (default `/converted_image`)  
- Change mode using `/set_mode` service (true=grayscale, false=color)
