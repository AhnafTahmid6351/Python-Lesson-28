from tkinter import *


window = Tk()
window.title("Getting started with widgets")
window.geometry('400x300')

label = Label(text="Hello there", fg="black", bg="white")

nameLabel = Label(text="Hello there", fg="black", bg="white")
nameEntry = Entry()
def display():
    name = nameEntry.get()
    Outputlabel = Label(text="Hi"+ name, fg="white", bg="Blue")
    print(Outputlabel)
btn = 
window.mainloop()
