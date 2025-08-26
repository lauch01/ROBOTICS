import rclpy
from rclpy.node import Node

from std_msgs.msg import Int8

import numpy as np

class MinimalSubscriber(Node):

    def __init__(self):
        super().__init__('suscriptor')
        self.subscription = self.create_subscription(
            Int8,
            'angles',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        angle = np.deg2rad(msg.data)
        m = np.array([[np.cos(angle), -np.sin(angle)], 
                      [np.sin(angle), np.cos(angle)]])
        
        print (m)
        
        self.get_logger().info('Angulo recibido: "%i"' % msg.data)


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = MinimalSubscriber()

    rclpy.spin(minimal_subscriber)

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()