from gpiozero import LED
from time import sleep

red = LED(17)
yellow = LED(19)
green = LED(21)

while True:
    red.on()
    sleep(5)
    red.off()
    
    yellow.on()
    sleep(2)
    yellow.off()
    
    green.on()
    sleep(5)
    green.off()

# LED has three functions .on(), .off(), .toggle(), .blink()