import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import time

class SpotWalker(Node):
    def __init__(self):
        super().__init__('spot_walker')
        self.publisher = self.create_publisher(Twist, '/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.loop)
        self.state = 'walk'
        self.counter = 0
        self.walk_steps = 40
        self.turn_steps = 20

    def loop(self):
        msg = Twist()

        if self.state == 'walk':
            msg.linear.x = 0.3
            self.counter += 1
            if self.counter >= self.walk_steps:
                self.counter = 0
                self.state = 'stop1'

        elif self.state == 'stop1':
            msg.linear.x = 0.0
            self.counter += 1
            if self.counter >= 10:
                self.counter = 0
                self.state = 'turn'

        elif self.state == 'turn':
            msg.angular.z = 1.5
            self.counter += 1
            if self.counter >= self.turn_steps:
                self.counter = 0
                self.state = 'stop2'

        elif self.state == 'stop2':
            msg.linear.x = 0.0
            self.counter += 1
            if self.counter >= 10:
                self.counter = 0
                self.state = 'walk'

        self.publisher.publish(msg)

    def stop(self):
        msg = Twist()
        msg.linear.x = 0.0
        msg.linear.y = 0.0
        msg.angular.z = 0.0
        for _ in range(20):
            self.publisher.publish(msg)
            time.sleep(0.05)

def main():
    rclpy.init()
    node = SpotWalker()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        node.timer.cancel()
        node.stop()
        time.sleep(1.0)
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
