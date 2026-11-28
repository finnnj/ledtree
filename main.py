import time
import math
import colorsys
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.clear()
    sin = math.sin(time.time()) / 2 + 0.5
    red, green, blue = colorsys.hsv_to_rgb(sin, 1.0, 0.25)
    red, green, blue = round(red * 255), round(green * 255), round(blue * 255)
    ledtree.ball(red, green, blue, 0.0, 0.0, sin, 0.2, True)
    ledtree.show()
    time.sleep(0.0042)
