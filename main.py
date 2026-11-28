import time
import math
import colorsys
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.clear()
    sin = math.sin(time.time())# / 2 + 0.5
    red, green, blue = ledtree.hsv_to_rgb((sin / 2) + 0.5, 0.5, 1.0)
    ledtree.plane(red, green, blue, "y", sin)
    ledtree.show()
    time.sleep(0.0042)
