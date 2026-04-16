import RPi.GPIO as gp
from time import sleep

from picamera import PiCamera

pir = 17
led = 18

gp.setmode(gp.BCM)
gp.setup(pir, gp.IN)
gp.setup(led, gp.OUT)

camera = PiCamera()
camera.brightness = 60
camera.contrast = 20
camera.resolution = (1024, 768)
camera.image_effect = "none"

camera.start_preview()
sleep(2)
camera.stop_preview()

try:
    while True:
        if gp.input(pir) == gp.HIGH:
            for i in range(3):
                gp.output(led, gp.HIGH)

            camera.capture("/home/Desktop/Pi/images.jpg")
        sleep(5)

finally:
    gp.cleanup()

