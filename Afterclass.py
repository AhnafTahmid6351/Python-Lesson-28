from tkinter import *
from datetime import date

def check_in():
    name = name_entry.get()
    current_date = date.today().strftime("%B %d, %Y")
    greeting_message = f"Welcome to the workshop, {name}!\nWe are thrilled to have you join us today.\nWorkshop Date: {current_date}"
    
    output_text.delete(1.0, END)
    output_text.insert(END, greeting_message)

window = Tk()
window.title("Workshop Participant Greeting")
window.geometry("450x350")

heading_label = Label(window, text="Workshop Participant Greeting", font=("Helvetica", 16, "bold"))
heading_label.pack(pady=15)

instruction_label = Label(window, text="Please enter your name below:")
instruction_label.pack(pady=5)

name_entry = Entry(window, width=30)
name_entry.pack(pady=5)

check_in_btn = Button(window, text="Check In", command=check_in)
check_in_btn.pack(pady=10)

output_text = Text(window, height=6, width=45)
output_text.pack(pady=10)

window.mainloop()