#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import json


class TASCBotSubscriber(Node):
    def __init__(self):
        super().__init__('tascbot_subscriber')

        self.telemetry_sub = self.create_subscription(
            String,
            'tascbot/telemetry',
            self.telemetry_callback,
            10
        )

        self.get_logger().info('TASCBot Subscriber has started!')
        self.get_logger().info('Listening to: tascbot/telemetry')

    def telemetry_callback(self, msg):
        try:
            data = json.loads(msg.data)

            gps = data.get("gps", {})
            motor = data.get("motor", {})
            dist = data.get("distance_m", None)
            name = data.get("robot_name", "Unknown")

            self.get_logger().info(
                f"{name} | lat={gps.get('lat')} lon={gps.get('lon')} "
                f"| left={motor.get('left')} right={motor.get('right')} "
                f"| dist_m={dist}"
            )
        except Exception as e:
            self.get_logger().warn(f"Bad telemetry message: {e}")


def main(args=None):
    rclpy.init(args=args)
    node = TASCBotSubscriber()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

        
        
