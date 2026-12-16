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

Either.title("TortainTheTemu Spotify")
Either.configure(bg= "#16006E")

albulm = tk.Label(Either, bg= "#16006E")
albulm.pack(pady=30)

button_row = tk.Frame(Either)
button_row.pack(pady=10)

tk.Button(button_row, text="Deadlock").pack(side="left", padx=5)
tk.Button(button_row, text="ChaosConstruct").pack(side="left", padx=5)

def on_click():
    for song in playlist:
        pygame.mixer.music.load("DeadLock.mp3")
        pygame.mixer.music.play()
        print(f"Your music: {song['name']}")
        while pygame.mixer.music.get_busy():
            time.sleep(1)
root = tk.Tk()


btn = tk.Button(root, text="Deadlock", command=on_click)
btn.pack(pady=20)

root.mainloop()


""" TripleT = tk.Label(
    Either,

    text = "Song: "
)
 """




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

import tkinter as tk


