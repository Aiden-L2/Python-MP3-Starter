import pygame
import time

playlist = [
    {
    "name": "ChaosConstruct",
    "file": "ChaosConstruct.mp3"
    },
    {
    "name": "Deadlock",
    "file": "DeadLock.mp3" 
    }
]

pygame.init()
pygame.mixer.init()


def choice():
    x = print(input("pick a song:"))

    if x == playlist:
        pygame.mixer.music.load(playlist["file"][x])
        pygame.mixer.music.play()
        
choice()

while pygame.mixer.music.get_busy():
    pygame.event.pump()
