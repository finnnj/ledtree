import time
import board
import random
import colorsys
import neopixel


class LEDTree:
    def __init__(self, num_pixels=200):
        self.pixels = neopixel.NeoPixel(board.D18, num_pixels, brightness=0.6, auto_write=False, pixel_order=neopixel.GRB)


    def show(self):
        """Makes buffered LED updates visible on the tree."""
        self.pixels.show()

    
    def pixel(self, red:int, green:int, blue:int, index:int):
        """Update the color of a single pixel."""
        if index > 99:
            self.pixels[index] = (red, green, blue)
        else:
            self.pixels[index] = (green, blue, red)


    def fill_noise(self, red:int, green:int, blue:int, density:float=0.5, starting_index:int=0, ending_index:int=199):
        """Fill a range of pixels at random with one color, with density specifying the frequency of recolored pixels from 0.0 to 1.0."""
        for i in range(starting_index, ending_index+1):
            if random.random() <= density: 
                self.pixel(red, green, blue, i)

    
    def fill(self, red:int, green:int, blue:int, starting_index:int=0, ending_index:int=199):
        """Fill a range of pixels with one color."""
        for i in range(starting_index, ending_index+1):
            self.pixel(red, green, blue, i)
    