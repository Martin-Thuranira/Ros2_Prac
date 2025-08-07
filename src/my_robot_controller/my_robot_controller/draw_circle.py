import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class DrawCircle(Node):
    def __init__(self):
        super().__init__('draw_circle')
        self.publisher_ = self.create_publisher(Twist, 'turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.angle = 0.0
        self.radius = 4.0
        self.speed = 1.0
        self.get_logger().info("Drawing circle with radius: {}".format(self.radius))

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = self.speed
        msg.angular.z = self.speed / self.radius
        self.publisher_.publish(msg)
        
        # Update angle for next iteration
        self.angle += msg.angular.z * 0.1
        if self.angle >= 2 * 3.14159:  # Full circle
            self.angle = 0.0
def main(args=None):
    rclpy.init(args=args)
    node = DrawCircle()
    rclpy.spin(node)
    #node.destroy_node()
    rclpy.shutdown()