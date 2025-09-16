from tkinter import *

window=Tk()

window.title=("press me!")
window.geometry=("500x600")

def handle_press(event):
    """print the charecter associated to key pressed"""
    print(event.char)

window.bind("<Key>", handle_press)

def handle_click(event):
    print("the button was clicked")

btn=Button(text="click me",bg="white",fg="black")
btn.pack()
btn.bind("<Button-1>", handle_click)

window.mainloop()


