from gpiozero import DigitalInputDevice, LED
from signal import pause

mq3 = DigitalInputDevice(14)
led = LED(17)

mq3.when_activated = led.on
mq3.when_deactivated = led.off

pause()