from gpiozero import LEDBoard, PWMOutputDevice, Button # alternatively you can use DigitalOutputDevice
from signal import pause

display = LEDBoard(17, 27, 22, 23, 24, 25, 5)
button = Button(2, bounce_time = 0.05, pull_up = True)
buzzer = PWMOutputDevice(18, frequency = 1000)

digits = [
    (1, 1, 1, 1, 1, 1, 0),
    (0, 1, 1, 0, 0, 0, 0),
    (1, 1, 0, 1, 1, 0, 1),
    (1, 1, 1, 1, 0, 0, 1),
    (0, 1, 1, 0, 0, 1, 1),
    (1, 0, 1, 1, 0, 1, 1),
    (1, 0, 1, 1, 1, 1, 1),
    (1, 1, 1, 0, 0, 0, 0),
    (1, 1, 1, 1, 1, 1, 1),
    (1, 1, 1, 1, 0, 1, 1)
]

vol = 0
display.value = digits[0]

def change_state():
    change_vol()
    change_display()

def change_vol():
    global vol
    vol = (vol + 1) % 10
    buzzer.value = vol / 9

def change_display():
    global vol
    display.value = digits[vol]

button.when_pressed = change_state
pause()