"""第一个 ROS2 练习节点：给小乌龟发速度指令，让它画圆。"""

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class TurtleCircle(Node):
    def __init__(self):
        # 节点(Node) = 产线上的"操作面板"，名字不能跟别的节点重
        super().__init__('turtle_circle_node')
        # 话题(Topic) = 通往乌龟的速度给定线；Twist = 线上跑的数据帧格式
        self.publisher = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        # 定时器 = 每 0.1 秒发一次，相当于 10Hz 的 PLC 扫描周期
        self.timer = self.create_timer(0.1, self.timer_callback)
        self.get_logger().info('开始发速度指令，小乌龟应该转圈了；Ctrl+C 停止')

    def timer_callback(self):
        msg = Twist()
        msg.linear.x = 2.0    # 线速度：前进 2.0 m/s
        msg.angular.z = 1.0   # 角速度：转向 1.0 rad/s，边走边转就是画圆
        self.publisher.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = TurtleCircle()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
