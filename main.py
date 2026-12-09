import time
import math
import socket
import colorsys
import ledtree as lt


HOST = "0.0.0.0"
PORT = 12250

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.bind((HOST, PORT))


tree = lt.LEDTree()


while True:
    data, addr = sock.recvfrom(1024)
    if data:
        string_command = data.decode("utf_8")
        if string_command:
            command = string_command.split("|")
            print(f"-> {string_command}")
            sock.sendto(b"ack", addr)

            if command[0] == "f": # fill
                tree.fill(int(command[1]), int(command[2]), int(command[3]))
                tree.show()
            elif command[0] == "p": # pixel
                tree.pixel_position(int(command[1]), int(command[2]), int(command[3]), float(command[4]), float(command[5]), float(command[6]))
                tree.show()
            elif command[0] == "c": # clear
                tree.clear()
                tree.show()
            elif command[0] == "s": # sphere
                tree.ball(int(command[1]), int(command[2]), int(command[3]), float(command[4]), float(command[5]), float(command[6]), float(command[7]), float(command[8]))
                tree.show()


def demo():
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
