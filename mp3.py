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
    for song in playlist:
        if x.lower() == song['name'].lower():
            pygame.mixer.music.load(playlist["file"])
            pygame.mixer.music.play()
            print("Your music:")

choice()

while pygame.mixer.music.get_busy():
    pygame.event.pump()
