import tkinter as tk

musical = tk.Tk()
musical.geometry("300x300")

tk.Label(musical, text="Top", bg="lightblue").pack(fill="x")
tk.Label(musical, text="Middle", bg="lightgreen").pack(fill="both", expand=True)
tk.Label(musical, text="Bottom", bg="lightpink").pack(fill="x")

button_row = tk.Frame(musical)
button_row.pack(pady=10)

tk.Button(button_row, text="OK").pack(side="left", padx=5)
tk.Button(button_row, text="Cancel").pack(side="left", padx=5)




musical.mainloop()