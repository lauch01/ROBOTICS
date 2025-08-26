import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/astrolau/Documents/ROBOTICS/ucbimt_ws/install/py_pubsub'
