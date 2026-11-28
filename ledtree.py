import time
import json
import math
import board
import random
from PIL import Image
import colorsys
import neopixel
from enum import StrEnum


class Axis(StrEnum):
    X = "x"
    Y = "y"
    Z = "z"


class LEDTree:
    def __init__(self, num_pixels=200):
        self.pixels = neopixel.NeoPixel(board.D18, num_pixels, brightness=0.6, auto_write=False, pixel_order=neopixel.GRB)
        with open("led_coords.json", "r", encoding="utf-8") as file:
            self.coordinates = json.load(file)


    def show(self):
        """Makes buffered pixel updates visible on the tree."""
        self.pixels.show()


    def clear(self, starting_index:int=0, ending_index:int=199):
        """Turns off a range of pixels."""
        self.fill(0, 0, 0, starting_index=starting_index, ending_index=ending_index)


    def calibrate(self):
        """Map individual pixels to their position on the tree."""
        self.clear()
        for i in range(200):
            self.pixel(255, 0, 0, i)
            self.show()
            time.sleep(0.1)
            self.clear()
        self.show()


    def hsv_to_rgb(self, hue:int, saturation:int, value:int):
        """Convert HSV color to RGB."""
        red, green, blue = colorsys.hsv_to_rgb(hue, saturation, value)
        red, green, blue = round(red * 255), round(green * 255), round(blue * 255)
        return red, green, blue

    
    def pixel_index(self, red:int, green:int, blue:int, index:int):
        """Update the color of a single pixel."""
        if index > 99:
            self.pixels[index] = (red, green, blue)
        else:
            self.pixels[index] = (green, blue, red)


    def pixel_position(self, red:int, green:int, blue:int, x:float, y:float, z:float):
        """Color a pixel based on its position on the tree."""
        pixel_distances = {}
        for pixel in self.coordinates:
            distance_from_target = math.sqrt(abs(pixel["x"] - x)**2 + abs(pixel["y"] - y)**2 + abs(pixel["z"] - z)**2)
            pixel_distances[distance_from_target] = pixel["index"]
        closest_pixel = pixel_distances[min(pixel_distances)]
        self.pixel_index(red, green, blue, closest_pixel)


    def ball(self, red:int, green:int, blue:int, x:float, y:float, z:float, r:float, fade:bool=True):
        """Draw a ball with specific position and radius, with optional color fade based on distance from center."""
        for pixel in self.coordinates:
            distance_from_target = math.sqrt(abs(pixel["x"] - x)**2 + abs(pixel["y"] - y)**2 + abs(pixel["z"] - z)**2)
            if distance_from_target <= r:
                brightness_multiplier = abs(r - distance_from_target)/r if fade else 1
                self.pixel_index(round(red*brightness_multiplier), round(green*brightness_multiplier), round(blue*brightness_multiplier), pixel["index"])


    def plane(self, red:int, green:int, blue:int, axis:Axis, position:float, thickness:float=0.05, fade:bool=True):
        """Draw a plane on the tree on a set axis and position along the normal of the axis."""
        for pixel in self.coordinates:
            distance_from_target = abs(pixel[axis] - position)
            if distance_from_target <= thickness:
                brightness_multiplier = abs(thickness - distance_from_target)/thickness if fade else 1
                self.pixel_index(round(red*brightness_multiplier), round(green*brightness_multiplier), round(blue*brightness_multiplier), pixel["index"])



    def fill_noise(self, red:int, green:int, blue:int, density:float=0.5, starting_index:int=0, ending_index:int=199):
        """Fill a range of pixels at random with one color, with density specifying the frequency of recolored pixels from 0.0 to 1.0."""
        for i in range(starting_index, ending_index+1):
            if random.random() <= density: 
                self.pixel_index(red, green, blue, i)

    
    def fill(self, red:int, green:int, blue:int, starting_index:int=0, ending_index:int=199):
        """Fill a range of pixels with one color."""
        for i in range(starting_index, ending_index+1):
            self.pixel_index(red, green, blue, i)


    def image(self, image_path:str, sampling:float=0.01, axis:Axis="x", position:float=0.0, thickness:float=0.05):
        img = Image.open(image_path).convert("RGB")
        img_size = img.size

        sampling_size = (round(img_size[0]*sampling), round(img_size[1]*sampling))

        for pixel in self.coordinates:
            distance_from_target = abs(pixel[axis] - position)
            if distance_from_target <= thickness:
                pixel_colors = []
                for x_offset in range(round(-sampling_size[0]/2), round(sampling_size[0]/2)):
                    for y_offset in range(round(-sampling_size[1]/2), round(sampling_size[1]/2)):
                        pixel_color = img.getpixel((round(pixel["x"]*img_size[0]+x_offset), round(pixel["y"]*img_size[1]+y_offset)))
                        pixel_colors.append(pixel_color)
                color_sum = tuple(sum(x) for x in zip(*pixel_colors))
                average_color = tuple(round(x/len(pixel_colors)) for x in color_sum)
                self.pixel_index(average_color[0], average_color[1], average_color[2], pixel["index"])
