import time
import math
import colorsys
import ledtree as lt


ledtree = lt.LEDTree()


#while True:
#    sin_norm = math.sin(time.time()) / 4 + 0.5
#    sin = math.sin(time.time()) / 4# + 0.5
#    time.sleep(0.0042)

ledtree.gif("astley.gif", 10, resize_scale=0.005)
ledtree.show()
