import time
import json
import math
import board
import random
from PIL import Image, ImageSequence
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


    def image(self, image_path:str, image_data:Image=None, sampling:float=0.05, axis:Axis="x", position:float=0.0, thickness:float=1.0):
        """Display an image on the tree's pixels."""
        if image_data:
            img = image_data
        elif image_path:
            with Image.open(image_path).convert("RGB") as img:
                width, height = img.size
                
                if axis == Axis.X:
                    u_axis, v_axis = "y", "z"
                    u_z_offset, v_z_offset = 0.5, 0.0
                elif axis == Axis.Y:
                    u_axis, v_axis = "x", "z"
                    u_z_offset, v_z_offset = 0.5, 0.0
                elif axis == Axis.Z:
                    u_axis, v_axis = "x", "y"
                    u_z_offset, v_z_offset = 0.5, 0.5
        
                sampling_size = (max(1, round(width*sampling)), max(1, round(height*sampling)))
        
                for pixel in self.coordinates:
                    distance_from_target = abs(pixel[axis] - position)
                    if distance_from_target <= thickness:
                        pixel_colors = []
                        for u_offset in range(round(-sampling_size[0]/2), round(sampling_size[0]/2)):
                            for v_offset in range(round(-sampling_size[1]/2), round(sampling_size[1]/2)):
                                u_position = round((1.0 - (pixel[u_axis] + u_z_offset)) * width + u_offset)
                                v_position = round((1.0 - (pixel[v_axis] + v_z_offset)) * height + v_offset)
                                if width > u_position >= 0 and height > v_position >= 0:
                                    pixel_color = img.getpixel((u_position, v_position))
                                    pixel_colors.append(pixel_color)
                    
                    if pixel_colors:
                        color_sum = tuple(sum(x) for x in zip(*pixel_colors))
                        average_color = tuple(round(x/len(pixel_colors)) for x in color_sum)
                        self.pixel_index(average_color[0], average_color[1], average_color[2], pixel["index"])


    def gif(self, gif_path:str, loops:int, sampling:float=0.05, axis:Axis="x", position:float=0.0, thickness:float=1.0):
        """Play a GIF on the tree's pixels."""
        with Image.open(gif_path) as gif:
            frames = []
            for frame in ImageSequence.Iterator(gif):
                duration = frame.info.get("duration", 100) / 1000.0
                frames.append((frame.copy().convert("RGB"), duration))

        for loop in range(loops):
            for frame, duration in frames:
                start_time = time.monotonic()
                self.image(None, frame, sampling, axis, position, thickness)
                self.show()
                elapsed = time.monotonic() - start_time
                time.sleep(max(0.0, duration - elapsed))
