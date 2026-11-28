import time
import ledtree as lt


ledtree = lt.LEDTree()


for i in range(200):
    ledtree.fill_noise(255, 0, 0)
    ledtree.show()
    time.sleep(0.01)
