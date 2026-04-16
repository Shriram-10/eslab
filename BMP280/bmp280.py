# pip install adafruit-circuitpython-bmp280

from time import sleep
from smbus2 import SMBus
from bmp280 import BMP280

try:
    bus = SMBus(1)

    sensor = BMP280(i2c_dev = bus)

    while True:
        temp = sensor.get_temperature()
        pressure = sensor.get_pressure()

        print(f"Temperature: {temp:.2f} C")
        print(f"Pressure: {pressure:.2f} hPa")

        sleep(1)
finally:
    bus.close()