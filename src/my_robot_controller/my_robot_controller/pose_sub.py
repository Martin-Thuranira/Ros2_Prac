import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose

class PoseSubscriber(Node):
    def __init__(self):
        super().__init__('pose_subscriber')
        self.subscription = self.create_subscription(
            Pose,
            'turtle1/pose',
            self.pose_callback,
            10)

    def pose_callback(self, msg):
        self.get_logger().info('Turtle Position: x={}, y={}, theta={}'.format(msg.x, msg.y, msg.theta))

def main(args=None):
    rclpy.init(args=args)
    node = Node('pose_subscriber')
    rclpy.spin(node)
    rclpy.shutdown()