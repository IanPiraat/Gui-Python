from tkinter import *
from tkinter import messagebox
import random
window = Tk()
window.geometry("500x500")
window.title("color picker")
startingcolors = ["red", "green", "blue", "yellow", "purple"]

selectedcolor = StringVar(window,value=startingcolors[0])


def change_background(event=None):
    i = colorlist.curselection()
    color = colorlist.get(i)
    window.configure(bg=color)
def insertcolor():
    Usercolor = colorentry.get()
    colorlist.insert(0,Usercolor)
    colorentry.delete(0,END)


colorlist = Listbox(window,bg="black",fg="white")
colorentry = Entry(window,bg="black",fg="white")
coloradd = Button(window,bg="green",fg="white",text="add color",command=insertcolor)

colorlist.configure(fg="white", bg="black")
for color in startingcolors:
    colorlist.insert(0,color)

colorentry.place(x=250,y=100)
colorlist.place(x=200,y=200)
coloradd.place(x=250,y=30)
colorlist.bind("<<ListboxSelect>>",change_background)



window.configure(bg="red")
window.mainloop()