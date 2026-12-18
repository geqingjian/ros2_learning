from setuptools import setup

package_name = 'turtle_circle'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Ge Qingjian',
    maintainer_email='593565729@qq.com',
    description='第一个 ROS2 练习节点：让小乌龟画圆',
    license='MIT',
    entry_points={
        'console_scripts': [
            'turtle_circle = turtle_circle.turtle_circle:main',
        ],
    },
)
