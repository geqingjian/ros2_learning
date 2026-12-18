# ROS2 学习记录

个人 ROS2 练习仓库，环境：Ubuntu 24.04 + ROS 2 Jazzy。

课程参考：古月居 ROS2 21 讲（https://gitee.com/guyuehome/ros2_21_tutorials），
源码另存于本地 `~/ros2_21_tutorials`，本仓库只放自己写的代码、练习脚本和笔记。

## 环境准备

```bash
source /opt/ros/jazzy/setup.bash
```

## 练习 1：让小乌龟画圆（turtle_circle）

终端 A 启动仿真器：

```bash
ros2 run turtlesim turtlesim_node
```

终端 B 启动自己写的发布节点：

```bash
cd ~/ros2_learning
colcon build --packages-select turtle_circle
source install/setup.bash
ros2 run turtle_circle turtle_circle
```

终端 C 偷看速度指令：

```bash
ros2 topic echo /turtle1/cmd_vel
```

## 常用验证

```bash
ros2 doctor
ros2 node list
ros2 topic list
```
