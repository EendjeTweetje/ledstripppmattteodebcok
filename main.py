import neopixel
from microbit import *

# LED-strip op pin0 met 60 leds
strip = neopixel.NeoPixel(pin0, 60)

while True:
    # alle leds rood maken
    for i in range(60):
        strip[i] = (255, 0, 0)   # Rood (R, G, B)

    strip.show()  # update de strip