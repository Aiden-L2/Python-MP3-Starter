import pygame
import time

playlist = [
    {
    "name": "Chaos",
    "file": "ChaosConstruct.mp3"
    },
    {
    "name": "Deadlock",
    "file": "DeadLock.mp3" 
    },
    {
    "name": "Playful",
    "file": "PlayfulMassacre.mp3" 
    },
    {
    "name": "Fire",
    "file": "PlayWithFire.mp3" 
    },
]
import tkinter as tk

Either = tk.Tk()
Either.geometry("300x200")

Either.title("idiot")
Either.configure(bg= "#16006E")

albulm = tk.Label(Either, bg= "#16006E")
albulm.pack(pady=30)

TripleT = tk.Label(
    Either,

    text = "Song: "
)





Either.mainloop()

pygame.init()
pygame.mixer.init()


def choice():
    boing = input("pick a song:")
    for song in playlist:
        if boing.lower() == song['name'].lower():
            pygame.mixer.music.load(song["file"])
            pygame.mixer.music.play()
            print(f"Your music: {song['name']}")
            while pygame.mixer.music.get_busy():
                time.sleep(1)
choice()

