import time

import board
import busio

from adafruit_bno08x import (
    BNO_REPORT_ACCELEROMETER,
    BNO_REPORT_GYROSCOPE,
    BNO_REPORT_ROTATION_VECTOR,
    # BNO_REPORT_MAGNETOMETER,
)
from adafruit_bno08x.i2c import BNO08X_I2C
# this corresponds to I2C1_SCL & I2C1_SDA on Jetson Orin Nano

class BNO085:
	def __init__(self, scl=board.SCL, sda=board.SDA):
		i2c = busio.I2C(board.SCL, board.SDA)
		self.bno = BNO08X_I2C(i2c)

		self.bno.enable_feature(BNO_REPORT_ACCELEROMETER)
		self.bno.enable_feature(BNO_REPORT_GYROSCOPE)
		# self.bno.enable_feature(BNO_REPORT_MAGNETOMETER)
		self.bno.enable_feature(BNO_REPORT_ROTATION_VECTOR)

	def read(self):
		accel_x, accel_y, accel_z = self.bno.acceleration
		gyro_x, gyro_y, gyro_z = self.bno.gyro
		quat_i, quat_j, quat_k, quat_real = self.bno.quaternion
		return accel_x, accel_y, accel_z, gyro_x, gyro_y, gyro_z, quat_i, quat_j, quat_k, quat_real
			

