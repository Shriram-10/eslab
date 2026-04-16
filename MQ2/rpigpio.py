import RPi.GPIO as gp
from time import sleep

mq2 = 2
led = 17

gp.setmode(gp.BCM)
gp.setup(mq2, gp.IN)
gp.setup(led, gp.OUT)

try:
    while True:
        # can be reversed, check in lab.
        if gp.input(mq2) == gp.LOW:
            gp.output(led, gp.HIGH)
        else:
            gp.output(led, gp.LOW)

        sleep(0.2)

except KeyboardInterrupt:
    gp.cleanup()