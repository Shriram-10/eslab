from gpiozero import DigitalInputDevice, LED
from signal import pause

mq2 = DigitalInputDevice(2)
led = LED(17)

# this can be reversed as well
mq2.when_deactivated = led.on
mq2.when_activated = led.off

pause()

# alternatively you can use mq2.value == 1 or 0 to check for gas presence.