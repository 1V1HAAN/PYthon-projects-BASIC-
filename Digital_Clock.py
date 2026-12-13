#This is a digital clock which tells the exact time

import tkinter as tk
from time import strftime


root = tk.Tk()
root.title("Digital Clock")
def time():
    string = strftime('%H:%M:%S %p \n %D')
    label.config(text=string)
    label.after(1000, time)

label = tk.Label(root, font = ('Arial', 75, 'bold'), background = 'turquoise', foreground = 'black')
label.pack(anchor = 'center')

time()

root.mainloop()
