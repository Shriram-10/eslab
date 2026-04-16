# event binding + pause() function used here.

from gpiozero import LED, Button
from signal import pause

led = LED(17)
button = Button(21)

# binding events - button is on only when pressed
button.when_pressed = led.on
button.when_released = led.off

# or alternatively, we could we can use the button as a switch as opposed to a circuit completion device
button.when_pressed = led.toggle

pause()