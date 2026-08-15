from tkinter import *

window = Tk()
window.title("Getting started with widgets")
window.geometry('400x300')

label = Label(text="Hello there", fg="black", bg="white")
label.pack(pady=5)

nameLabel = Label(text="Enter your name:", fg="black", bg="white")
nameLabel.pack(pady=5)

nameEntry = Entry()
nameEntry.pack(pady=5)

def display():
    name = nameEntry.get()
    Outputlabel = Label(text="Hi " + name, fg="white", bg="blue")
    Outputlabel.pack(pady=5)

submit_btn = Button(text="Submit", command=display)
submit_btn.pack(pady=10)

window.mainloop()
