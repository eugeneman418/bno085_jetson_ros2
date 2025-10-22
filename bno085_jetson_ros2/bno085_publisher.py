import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from rclpy.parameter import Parameter
from bno085_jetson_ros2.bno085 import BNO085  # Import the BNO085 class
import yaml

class BNO085Publisher(Node):
    def __init__(self):
        super().__init__('bno085_publisher')

        # Declare the parameter for update rate (default is 10.0 Hz)
        self.declare_parameter('update_rate', 10.0)
        self.update_rate = self.get_parameter('update_rate').get_parameter_value().double_value

        # Create a publisher for the IMU data
        self.publisher_ = self.create_publisher(Imu, 'bno085_data', 10)

        # Initialize BNO085 sensor
        self.bno085 = BNO085()
        
        # Timer to publish data based on the update rate parameter
        self.timer = self.create_timer(1.0 / self.update_rate, self.publish_data)  # Frequency set by update_rate

    def publish_data(self):
        # Read data from the BNO085 sensor
        accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z, quat_i, quat_j, quat_k, quat_real = self.bno085.read()

        # Create an Imu message
        imu_msg = Imu()

        # Fill in the IMU message fields
        imu_msg.header.stamp = self.get_clock().now().to_msg()
        imu_msg.header.frame_id = 'base_link'

        # Accelerometer data
        imu_msg.linear_acceleration.x = accel_x
        imu_msg.linear_acceleration.y = accel_y
        imu_msg.linear_acceleration.z = accel_z

        # Gyroscope data
        imu_msg.angular_velocity.x = gyro_x
        imu_msg.angular_velocity.y = gyro_y
        imu_msg.angular_velocity.z = gyro_z

        # Quaternion data (orientation)
        imu_msg.orientation.x = quat_i
        imu_msg.orientation.y = quat_j
        imu_msg.orientation.z = quat_k
        imu_msg.orientation.w = quat_real

        # Publish the message
        self.publisher_.publish(imu_msg)
        self.get_logger().info(f'Publishing IMU data at {self.update_rate} Hz')

def main(args=None):
    rclpy.init(args=args)

    # Create and spin the BNO085Publisher node
    bno085_publisher = BNO085Publisher()
    rclpy.spin(bno085_publisher)

    # Cleanup on shutdown
    bno085_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()

