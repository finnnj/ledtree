import time
import math
import colorsys
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.clear()
    sin = math.sin(time.time()) / 4# + 0.5
    ledtree.plane((1 - sin), (1- sin), sin, "x", sin)
    ledtree.show()
    time.sleep(0.0042)
