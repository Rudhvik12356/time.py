from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
import time

screen = Tk()

hour = StringVar()
min = StringVar()
sec = StringVar()

hour.set("00")
min.set("00")
sec.set("00")

screen.config(background = "red")
screen.geometry("700x700")
screen.title("Listboxes")

hourEntry = Entry(screen, width = 3, font = "Arial 20")
hourEntry.place(x = 300, y = 300)

minEntry = Entry(screen, width = 3, font = "Arial 20")
minEntry.place(x = 380, y = 300)

secEntry = Entry(screen, width = 3, font = "Arial 20")
secEntry.place(x = 460, y = 300)

def startCountdown():
    pass
    
countdown = Button(screen, text = "Countdown", bd = 5, command = startCountdown)
countdown.place(x = 300, y = 400)
screen.mainloop()