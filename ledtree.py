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
            self.pixels[index] = (max(0, green-24), blue, max(0, red-24))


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


    def _compute_pixel_regions(self, width:int, height:int, sampling:float=0.05, axis:Axis="x", position:float=0.0, thickness:float=1.0):
        if axis == Axis.X:
            u_axis, v_axis = "y", "z"
            u_z_offset, v_z_offset = 0.5, 0.0
        elif axis == Axis.Y:
            u_axis, v_axis = "x", "z"
            u_z_offset, v_z_offset = 0.5, 0.0
        elif axis == Axis.Z:
            u_axis, v_axis = "x", "y"
            u_z_offset, v_z_offset = 0.5, 0.5

        half_width = max(1, round(width * sampling)) // 2
        half_height = max(1, round(height * sampling)) // 2

        pixel_regions = []
        for pixel in self.coordinates:
            distance_from_target = abs(pixel[axis] - position)
            if distance_from_target <= thickness:
                u_center = round((1.0 - (pixel[u_axis] + u_z_offset)) * width)
                v_center = round((1.0 - (pixel[v_axis] + v_z_offset)) * height)

                left = max(0, u_center - half_width)
                top = max(0, v_center - half_height)
                right = min(width, u_center + half_width + 1)
                bottom = min(height, v_center + half_height + 1)

                if right > left and bottom > top:
                    pixel_regions.append((pixel["index"], (left, top, right, bottom)))

        return pixel_regions


    def image(self, image_path:str, image_data:Image=None, sampling:float=0.05, resize_scale:float=1.0, axis:Axis="x", position:float=0.0, thickness:float=1.0):
        """Display an image on the tree's pixels."""
        if image_data:
            image = image_data
        elif image_path:
            image = Image.open(image_path).convert("RGB")
        
        rgb_image = image.convert("RGB").resize((max(round(image.size[0] * resize_scale), 1), max(round(image.size[1] * resize_scale), 1)))

        pixel_regions = self._compute_pixel_regions(rgb_image.size[0], rgb_image.size[1], sampling, axis, position, thickness)
        
        image_pixels = []
        for index, region in pixel_regions:
            average_color = rgb_image.crop(region).resize((1,1), Image.Resampling.BILINEAR).getpixel((0,0))
            image_pixels.append((index, average_color[0], average_color[1], average_color[2]))

        for index, r, g, b in image_pixels:
            self.pixel_index(r, g, b, index)


    def gif(self, gif_path:str, loops:int, sampling:float=0.05, resize_scale:float=1.0, axis:Axis="x", position:float=0.0, thickness:float=1.0):
        """Play a GIF on the tree's pixels."""
        with Image.open(gif_path) as gif:
            pixel_regions = self._compute_pixel_regions(max(round(gif.width * resize_scale), 1), max(round(gif.height * resize_scale), 1), sampling, axis, position, thickness)
            frame_count = gif.n_frames
            rendered_frames = []

            rendering_index = 0
            for frame in ImageSequence.Iterator(gif):
                print(f"\r\033[KRendering GIF frame {rendering_index+1} of {frame_count}" + " "*10, end="", flush=True)
                duration = frame.info.get("duration", 100) / 1000.0
                rgb_frame = frame.convert("RGB").resize((max(round(frame.size[0] * resize_scale), 1), max(round(frame.size[1] * resize_scale), 1)))

                frame_pixels = []
                for index, region in pixel_regions:
                    average_color = rgb_frame.crop(region).resize((1,1), Image.Resampling.BILINEAR).getpixel((0,0))
                    frame_pixels.append((index, average_color[0], average_color[1], average_color[2]))

                rendered_frames.append((frame_pixels, duration))
                rendering_index += 1

        for loop in range(loops):
            print(f"\r\033[KDisplaying GIF loop {loop+1} of {loops}", end="", flush=True)
            for frame_pixels, duration in rendered_frames:
                start_time = time.monotonic()
                for index, r, g, b in frame_pixels:
                    self.pixel_index(r, g, b, index)
                self.show()

                remaining_time = duration - (time.monotonic() - start_time)
                if remaining_time > 0:
                    time.sleep(remaining_time)
        
        print("\r\033[KGIF display complete", end="", flush=True)
