import time
import ledtree as lt


ledtree = lt.LEDTree()


while True:
    ledtree.fill(255, 0, 0)
    time.sleep(1)
    ledtree.fill(0, 255, 0)
    time.sleep(1)
    ledtree.fill(0, 0, 255)
    time.sleep(1)
