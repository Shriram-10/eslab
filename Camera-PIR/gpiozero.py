from gpiozero import MotionSensor, LED
from picamera import PiCamera
from signal import pause
from time import sleep
from datetime import datetime

pir = MotionSensor(4)
led = LED(17)

camera = PiCamera()
camera.resolution = (1024, 768)
camera.brightness = 60
camera.contrast = 20
camera.image_effect = "negative" # none

camera.start_preview()
sleep(2)
camera.stop_preview()

def capture_photo():
    led.blink(on_time = 0.1, off_time = 0.1, n = 3, background = False)

    filepath = "/home/pi/Desktop/intruder.jpg"
    camera.capture(filepath)

    led.off()

pir.when_motion = capture_photo
pir.wait_for_no_motion()

pause()

