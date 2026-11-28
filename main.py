import time
import ledtree as lt


ledtree = lt.LEDTree()


for i in range(200):
    ledtree.pixel(255, 0, 0, i)
    ledtree.show()
    time.sleep(0.01)
