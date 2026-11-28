import time
import math
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.clear()
    y_position = math.sin(time.time()) / 2 + 0.5
    ledtree.ball(0, 0, 127, 0.0, 0.0, y_position, 0.1, True)
    ledtree.show()
    time.sleep(0.05)
