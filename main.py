import time
import math
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.clear()
    sin = math.sin(time.time()) / 2 + 0.5
    ledtree.ball(255*sin, 255*(1-sin), 255, sin, (1-sin), sin, 0.2, True)
    ledtree.show()
    time.sleep(0.05)
