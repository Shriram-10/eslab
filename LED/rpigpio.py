import RPi.GPIO as gp
from time import sleep

gp.setmode(gp.BCM)

red, yellow, green = 17, 19, 21

gp.setup(red, gp.OUT)
gp.setup(yellow, gp.OUT)
gp.setup(green, gp.OUT)

try:
    while True:
        gp.output(red, gp.HIGH)
        sleep(5)
        gp.output(red, gp.LOW)
        
        gp.output(yellow, gp.HIGH)
        sleep(2)
        gp.output(yellow, gp.LOW)
        
        gp.output(green, gp.HIGH)
        sleep(5)
        gp.output(green, gp.LOW)

except KeyboardInterrupt:
    gp.cleanup()

# In RPi.GPIO we have GPIO.setmode(GPIO.BOARD/GPIO.BCM)
# we have GPIO.setup(pin_no, GPIO.IN/GPIO.OUT)
# we have GPIO.output/GPIO.input(pin_no, GPIO.HIGH/GPIO.LOW)
# we have GPIO.cleanup()