import pygame
import time

playlist = [
    {
    "name": "ChaosConstruct",
    "file": "ChaosConstruct.mp3",
    "image": "Playful.png",
    },
    {
    "name": "Deadlock",
    "file": "DeadLock.mp3",
    "image": "",
    },
    {
    "name": "PlayfulMassacre",
    "file": "PlayfulMassacre.mp3", 
    "image": "",
    },
    {
    "name": "PlayingWithFire",
    "file": "PlayWithFire.mp3", 
    "image": "",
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
        bg = "#16006E",
        fg="lime",
        relief=("raised"),
        font=("Arial", 11, "bold"),
        command=lambda f=song["file"], n=song["name"], i=song["image"]: choice(f, n, i)
    ).pack(pady=10)

Either.mainloop()








