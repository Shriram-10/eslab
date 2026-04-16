import adafruit_dht
import board
from time import sleep

dht = adafruit_dht.DHT22(board.D4)

while True:
    try:
        temp = dht.temperature
        humidity = dht.humidity

        print(f"Temp: {temp} C")
        print(f"humidity: {humidity} %")

    except RuntimeError:
        print("retrying...")

    sleep(2)


# pip install python3-pip adafruit-blinka
# pip install adafruit-circuitpython-dht
# import board for adafruit numbering
# board.D4 means GPIO 4
# initialisation: adafruit_dht.DHT22(board.D4)
# .temperature, .humidity give the reading of the sensor