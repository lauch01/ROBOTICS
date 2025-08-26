import sys

from ucbimt_interfaces.srv import Rot
import rclpy
from rclpy.node import Node


class MinimalClientAsync(Node):

    def __init__(self):
        super().__init__('minimal_client_async')
        self.cli = self.create_client(AddTwoInts, 'add_two_ints')
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('service not available, waiting again...')
        self.req = AddTwoInts.Request()

    def send_request(self, angle, px, py, pz):
        self.req.angle = angle
        self.req.px = px
        self.req.py = py
        self.req.pz = pz

        return self.cli.call_async(self.req)


def main():
    rclpy.init()

    minimal_client = MinimalClientAsync()
    future = minimal_client.send_request(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]))
    rclpy.spin_until_future_complete(minimal_client, future)
    response = future.result() #peticion
    minimal_client.get_logger().info(
        'Responses: %f %f %f' % #formato del mensaje responses y 3 var
        response.fx, response.fy, response.fz )#var resp name
    minimal_client.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()