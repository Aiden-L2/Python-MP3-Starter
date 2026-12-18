import pygame
import time

playlist = [
    {
    "name": "ChaosConstruct",
    "file": "ChaosConstruct.mp3",
    "image": "ChaosConstruct.png",
    },
    {
    "name": "Deadlock",
    "file": "DeadLock.mp3",
    "image": "Deadlock.png",
    },
    {
    "name": "PlayfulMassacre",
    "file": "PlayfulMassacre.mp3", 
    "image": "Playful.png",
    },
    {
    "name": "PlayingWithFire",
    "file": "PlayingWithFire.mp3", 
    "image": "PlayingWithFire.png",
    },
    {
    "name": "DOES HE SAC THE QUEEN?!?!?!?!?!(sound board)",
    "file": "SAC THE QUEEN.mp3", 
    "image": "Image5.png",
    },
]
import tkinter as tk

Either = tk.Tk()
Either.geometry("600x600")

Either.title("TortainTheTemu Spotify")
Either.configure(bg= "#16006E")

albulm = tk.Label(Either, bg= "#16006E")
albulm.pack(pady=30)

button_row = tk.Frame(Either)
button_row.pack(pady=10)


pygame.init()
pygame.mixer.init()

def choice(file, name, image):
    pygame.mixer.music.load(file)
    pygame.mixer.music.play()
    TripleT.config(text="Playing: " + name)
    img = tk.PhotoImage(file=image)
    pic.config(image=img)
    pic.image = img



import tkinter as tk

TripleT = tk.Label(
    Either,
    text = "Song choice: ",
    bg = "#16006E",
    fg = "Black",
    font=("Arial", 11, "bold"),
)

pic = tk.Label(Either,)
pic.pack(pady=25)

for song in playlist:
    tk.Button(
        Either,
        text=song["name"],
        width=30,
        bg = "#158DAC",
        fg="White",
        relief=("raised"),
        font=("Arial", 11, "bold"),
        command=lambda f=song["file"], n=song["name"], i=song["image"]: choice(f, n, i)
    ).pack(pady=10)

Either.mainloop()








