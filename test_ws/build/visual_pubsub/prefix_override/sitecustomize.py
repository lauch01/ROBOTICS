import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/home/astrolau/Documents/ROBOTICS/test_ws/install/visual_pubsub'
