from tkinter import *
from tkinter import messagebox

window=Tk()

window.title=("press me!")
window.geometry=("500x600")

def message():
    messagebox.showwarning("Alert","Stop virus found!")

btn=Button(text="scan for virus",command=message,bg="white",fg="black")
btn.pack()

window.mainloop()