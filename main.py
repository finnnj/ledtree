import time
import math
import colorsys
import ledtree as lt


tree = lt.LEDTree()


tree.clear()

for i in range(200):
    sin = math.sin(i / 10) / 2 + 0.5
    tree.ball(0, 128, 128, 0, 0, sin, 0.25)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(200):
    sin = math.sin(i / 20) / 4
    tree.plane(128, 128, 0, "y", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(200):
    sin = math.sin(i / 20) / 4
    tree.plane(128, 0, 128, "x", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(200):
    sin = math.sin(i / 20) / 2 + 0.5
    tree.plane(128, 0, 0, "z", sin)
    tree.show()
    time.sleep(0.001)
    tree.clear()

for i in range(200):
    sin = math.sin(i / 10) / 4
    tree.ball(0, 0, 128, sin, 0, 0.5, 0.25)
    tree.show()
    time.sleep(0.001)
    tree.clear()

tree.image("rybg.png")
tree.show()
time.sleep(4)

tree.image("rybg.png", axis="y")
tree.show()
time.sleep(4)

tree.image("rybg.png", axis="z")
tree.show()
time.sleep(4)

tree.gif("banana.gif", 20, resize_scale=0.25)

tree.clear()
tree.show()
