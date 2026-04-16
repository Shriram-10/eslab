import RPi.GPIO as gp
from time import sleep

mq3 = 14
led = 17

gp.setmode(gp.BCM)
gp.setup(mq3, gp.IN)
gp.setup(led, gp.OUT)

try:
    while True:
        if gp.input(mq3) == gp.HIGH:
            gp.output(led, gp.HIGH)
        else:
            gp.output(led, gp.LOW)
        sleep(0.5)
except KeyboardInterrupt:
    gp.cleanup()