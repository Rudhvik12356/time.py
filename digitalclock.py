from tkinter import *
from tkinter.ttk import *
from tkinter import messagebox
from time import strftime

screen = Tk()

def showTime():
    data = strftime("%H: %M: %S %p %Z")
    date = strftime(" %Y/ %m/ %d - %a")
    print(data, date)
    timeLabel.config(text = data + " "+ date)
    timeLabel.after(1000, showTime)
    
screen.config(background = "red")
screen.geometry("700x700")
screen.title("Listboxes")

timeLabel = Label(screen, text ="", font  = "Arial 20", background="blue", foreground = "orange")
timeLabel.place(x = 350, y = 350, anchor = "center")

displayTime = Button(screen, text = "Display Time", command=showTime)
displayTime.place(x=  200, y=  200)
screen.mainloop()