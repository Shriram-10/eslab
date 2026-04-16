import RPi.GPIO as gp
from time import sleep

led = 17
button = 2

gp.setmode(gp.BCM)

gp.setup(led, gp.OUT)
gp.setup(button, gp.IN, pull_up_down = gp.PUD_DOWN)

try:
    while True:
        if gp.input(button) == gp.HIGH:
            gp.output(led, gp.HIGH)
        else:
            gp.output(led, gp.LOW)

        sleep(0.01)

except KeyboardInterrupt:
    gp.cleanup()

# PUD_DOWN for default low, PUD_UP for default
# use delay in while loop or bounce_time=0.1