from gpiozero import PWMLED, Button
from signal import pause

led = PWMLED(17)
button = Button(21)

brightness_levels = [0, 0.25, 0.5, 0.75, 1]
i = 0

def change_brightness():
    global i
    i = (i + 1) % len(brightness_levels)
    led.value = brightness_levels[i]

button.when_pressed = change_brightness

pause()

# led.value for PWMLED instance