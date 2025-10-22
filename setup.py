from setuptools import find_packages, setup
import os
from glob import glob

package_name = 'bno085_jetson_ros2'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name), glob('launch/*.launch.py')),
        (os.path.join('share', package_name, 'config'), glob('config/*.yaml')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Eugene Wu',
    maintainer_email='Y.Wu-55@student.tudelft.nl',
    description='Adafruit BNO085 Jetson Nano ROS2 Node',
    license='GPL-3.0-only',
    extras_require={
        'test': [
            'pytest',
        ],
    },
    entry_points={
        'console_scripts': [
        'bno085_publisher = bno085_jetson_ros2.bno085_publisher:main',
        ],
    },
)
