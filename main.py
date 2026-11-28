import time
import math
import colorsys
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    sin_norm = math.sin(time.time()) / 4 + 0.5
    sin = math.sin(time.time()) / 4# + 0.5

    ledtree.image("crt.png")

    ledtree.clear()
    ledtree.show()
    time.sleep(0.0042)
