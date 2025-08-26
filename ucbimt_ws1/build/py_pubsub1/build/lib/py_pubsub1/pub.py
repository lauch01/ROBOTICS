import rclpy #libreria de python de ros2 ros es un framework, una coleccion de herramientas
from rclpy.node import Node#un piblicador y un suscriptor necesitan comunicarse mediante un topico

from std_msgs.msg import String


class MinimalPublisher(Node):#estamosheredando y extendiendo el nodo

    def __init__(self):#constructor
        super().__init__('publicadorcito')#nombre del nodo era minimal_publisher
        self.publisher_ = self.create_publisher(String, 'mensajito', 10)#aca esta creando, asignar a la variable publiser para crear un publicador, los argumentos que necesita es el tipo de mensaje y el tippo y el nombre, era topoic, pero ahora sera mensajito
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)#se define una instancia tiempo de publicacion en segundos
        self.i = 0

    def timer_callback(self):#un callback es aquella funcion que se ejecuta a traves de un evento, en este caso es un callback de tiempo, que se ejecuta cada 0.5 segundos de acuerdo a timer_period
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)#publica
        self.get_logger().info('Publishing: "%s"' % msg.data)#imprime
        self.i += 1


def main(args=None):
    rclpy.init(args=args)#iniciamos nodo

    minimal_publisher = MinimalPublisher()#instanciamos la clase

    rclpy.spin(minimal_publisher)#si no hay esto, no se publica el nodo, y aca es donde se publica toda la logica infinitamente hasta ctr C despues ...

    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
    #como copiar el ejercicio?
    