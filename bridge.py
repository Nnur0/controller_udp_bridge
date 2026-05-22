import pygame
import socket
import json

WSL_IP = "172.19.78.233" 
PORT = 5005
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

pygame.init()
pygame.joystick.init()

if pygame.joystick.get_count() == 0:
    print("Kein Controller gefunden!")
    exit()

joy = pygame.joystick.Joystick(0)
joy.init()

print(f"Sende Daten...")

while True:
    pygame.event.pump()
    data = {
        "axes": [joy.get_axis(i) for i in range(joy.get_numaxes())],
        "buttons": [joy.get_button(i) for i in range(joy.get_numbuttons())]
    }
    sock.sendto(json.dumps(data).encode(), (WSL_IP, PORT))
    pygame.time.wait(20) 
