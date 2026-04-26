import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class SpotFlip(Node):
    def __init__(self):
        super().__init__('spot_flip')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.05, self.flip)
        self.counter = 0
        self.done = False

    def flip(self):
        if self.done:
            return

        msg = Twist()

        if self.counter < 10:
            msg.linear.x = 0.5
        elif self.counter < 30:
            msg.linear.x = 0.8
            msg.angular.z = 3.14
        elif self.counter < 50:
            msg.linear.x = 0.8
            msg.angular.z = 3.14
        elif self.counter < 60:
            msg.linear.x = 0.3
            msg.angular.z = 0.0
        else:
            msg.linear.x = 0.0
            msg.angular.z = 0.0
            self.done = True

        self.publisher.publish(msg)
        self.counter += 1

def main():
    rclpy.init()
    node = SpotFlip()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        msg = Twist()
        node.publisher.publish(msg)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
