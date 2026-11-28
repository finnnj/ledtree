import time
import board
import random
import colorsys
import neopixel


class LEDTree:
    def __init__(self, num_pixels=200):
        self.pixels = neopixel.NeoPixel(board.D18, num_pixels, brightness=0.6, auto_write=False, pixel_order=neopixel.GRB)


    def fill(self, red, green, blue):
        self.pixels.fill((green, red, blue), 0, 99)
        self.pixels.fill((red, green, blue), 100, 199)
        self.pixels.show()
