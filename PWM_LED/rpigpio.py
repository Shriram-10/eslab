import RPi.GPIO as gp
from time import sleep

led = 17
button = 19

gp.setmode(gp.BCM)
gp.setup(led, gp.OUT)
gp.setup(button, gp.IN, pull_up_down = gp.PUD_DOWN)

pwm = gp.PWM(led, 1000)
pwm.start(0)

brightness_levels = [0, 25, 50, 75, 100]
i = 0

try:
    while True:
        if gp.input(button) == gp.HIGH:
            i = (i + 1) % len(brightness_levels)
            pwm.ChangeDutyCycle(brightness_levels[i])
            sleep(0.01)

except KeyboardInterrupt:
    pwm.stop()
    gp.cleanup()

# PWM initialisation by gp.PWM(pin_no, frequency)
# pwm.start(0), pwm.stop()
# pwm.ChangeDutyCycle(intensity {0 - 100})