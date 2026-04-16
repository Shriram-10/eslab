# pip install smbus2 Rpi.bme280

import smbus2
import bme280
from time import sleep

PORT = 1
ADDRESS = 0x76 # check if it is 76 or 77 using i2cdetect -y 1


bus = smbus2.SMBus(PORT)

calibration_params = bme2.load_calibration_params(bus, ADDRESS)

try:
    while True:
        data = bme280.sample(bus, ADDRESS, calibration_params)
        print(f"temp: {data.temperature} C")
        print(f"pressure: {data.pressure} hPa")

        sleep(1)

finally:
    bus.close()