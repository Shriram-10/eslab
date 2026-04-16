import RPi.GPIO as gp
from time import sleep

display = [17, 27, 22, 23, 24, 25, 5]
buzzer = 18
button = 2

gp.setmode(gp.BCM)

for pin in display:
    gp.setup(pin, gp.OUT)

gp.setup(button, gp.IN, pull_up_down = gp.PUD_DOWN)

digits = [
    [1, 1, 1, 1, 1, 1, 0],
    [0, 1, 1, 0, 0, 0, 0], 
    [1, 1, 0, 1, 1, 0, 1],
    [1, 1, 1, 1, 0, 0, 1],
    [0, 1, 1, 0, 0, 1, 1],
    [1, 0, 1, 1, 0, 1, 1],
    [1, 0, 1, 1, 1, 1, 1],
    [1, 1, 1, 0, 0, 0, 0],
    [1, 1, 1, 1, 1, 1, 1],
    [1, 1, 1, 1, 0, 1, 1]
]

vol = 0

buzzer_pwm = gp.PWM(buzzer, 1000)
buzzer_pwm.start(0)

def change_state():
    change_vol()
    reset_display()
    change_display()

def change_vol():
    global vol
    vol = (vol + 1) % 10
    buzzer_pwm.ChangeDutyCycle(vol * 11)

def reset_display():
    for pin in display:
        gp.output(pin, gp.LOW)

def change_display():
    global vol
    for i in range(7):
        if digits[vol][i]:
            gp.output(display[i], gp.HIGH)

try:
    for i in range(7):
        if digits[vol][i]:
            gp.output(display[i], gp.HIGH)
    while True:
        if gp.input(button) == gp.HIGH:
            change_state()

        sleep(0.5)
except KeyboardInterrupt:
    buzzer_pwm.stop()
    gp.cleanup()
