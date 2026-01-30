#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json
import math
import time


class TASCBotPublisher(Node):
    def __init__(self):

        # Initialize simulation variables
        self.counter = 0
        self.base_lat = 43.6532 #eng building coordinates
        self.base_lon = -79.3832

        super().__init__('tascbot_publisher')

        self.telemetry_pub = self.create_publisher(String, 'tascbot/telemetry', 10)
        self.timer = self.create_timer(1.0, self.publish_telemetry)

        self.get_logger().info('TASCBot Publisher has started!')

    def publish_telemetry(self):
        msg = String()
        now = time.time()

        telemetry = {
            "stamp": now,
            "robot_name": "TASCBot",
            "gps": {
                "lat": 43.6532,
                "lon": -79.3832
            },
            "motor": {
                "left": round(math.sin(now), 3),
                "right": round(math.cos(now), 3)
            },
            "distance_m": round(1.5 + 0.5 * math.sin(now * 1.3), 3)
        }

        msg.data = json.dumps(telemetry)
        self.telemetry_pub.publish(msg)
        self.get_logger().info(f"TASCBot telemetry published: {msg.data}")


def main(args=None):
    rclpy.init(args=args)
    node = TASCBotPublisher()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

