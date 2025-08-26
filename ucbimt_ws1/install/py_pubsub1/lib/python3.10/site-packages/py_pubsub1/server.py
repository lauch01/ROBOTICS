from ucbimt_interfaces.srv import Rot
import rclpy
from rclpy.node import Node


class MinimalService(Node):

    def __init__(self):
        super().__init__('minimal_service')
        self.srv = self.create_service(AddTwoInts, 'add_two_ints', self.add_two_ints_callback)

    def add_two_ints_callback(self, request, response):
        #logica
        angle = request.angle
        px = request.px
        py = request.py
        pz = request.pz
        #response.sum = request.a + request.b
        #prove
        response.fx = px+1
        response.fy = py+1
        response.fz = pz+1
        self.get_logger().info('Incoming request\na: %d b: %d' % (request.fx, request.fy))

        return response


def main():
    rclpy.init()

    minimal_service = MinimalService()

    rclpy.spin(minimal_service)

    rclpy.shutdown()


if __name__ == '__main__':
    main()