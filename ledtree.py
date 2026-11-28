import time
import board
import random
import colorsys
import neopixel


class LEDTree:
    def __init__(self, num_pixels=200):
        self.pixels = neopixel.NeoPixel(board.D18, num_pixels, brightness=0.6, auto_write=False, pixel_order=neopixel.GRB)


    def show(self):
        self.pixels.show()

    
    def pixel(self, red, green, blue, index):
        if index > 99:
            self.pixels[index] = (red, green, blue)
        else:
            self.pixels[index] = (green, blue, red)


    def fill_noise(self, red, green, blue, density=0.5, starting_index=0, ending_index=199):
        for i in range(starting_index, ending_index+1):
            if random.random() < density: 
                self.pixel(red, green, blue, i)

    
    def fill(self, red, green, blue, starting_index=0, ending_index=199):
        for i in range(starting_index, ending_index+1):
            self.pixel(red, green, blue, i)
    