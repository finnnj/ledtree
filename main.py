import time
import math
import colorsys
import ledtree as lt


tree = lt.LEDTree()


tree.clear()

for i in range(1024):
    sin = math.sin(i / 1000) / 2 + 0.5
    tree.ball(0, 128, 128, 0, 0, sin, 0.25)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(1024):
    sin = math.sin(i / 1000) / 2
    tree.plane(128, 128, 0, "y", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(1024):
    sin = math.sin(i / 1000) / 2
    tree.plane(128, 128, 0, "x", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(1024):
    sin = math.sin(i / 1000) / 2 + 0.5
    tree.plane(128, 128, 0, "z", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(1024):
    sin = math.sin(i / 1000) / 4
    tree.ball(0, 128, 128, sin, 0, 0, 0.25)
    tree.show()
    time.sleep(0.001)
    tree.clear()
