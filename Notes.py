from tkinter import *
from tkinter.filedialog import *
window = Tk()
window.geometry("1000x500")
window.title("")
def Additem () :
    NotesBox_listbox.insert(0,Entry_entry.get())
    Entry_entry.delete(0,END)
def Deleteitem() :
    i = NotesBox_listbox.curselection()
    if i :
        NotesBox_listbox.delete(i)
def Openfile() :
    file= askopenfile(title="open")
    if file is not None:
        NotesBox_listbox.delete(0,END)
        items = file.readlines()
        for item in items:
            NotesBox_listbox.insert(END,item.strip())
def Savefile() :
    file=asksaveasfile(defaultextension=".txt")
    if file is not None :
        for item in NotesBox_listbox.get(0,END) :
           print(item.strip(),file=file) 
    NotesBox_listbox.delete(0,END)


    




#Elements
Save_button = Button(window,bg="white",fg="black",font=("arial",20,"bold"),text="save",width=15,command=Savefile)
Entry_entry = Entry(window,bg="#0A0A0A",fg="white",font=("arial",20,"bold"),width=30)
Open_button = Button(window,bg="white",fg="black",font=("arial",15,"bold"),text="Open",width=15,command=Openfile)
Delete_button = Button(window,bg="white",fg="black",font=("arial",15,"bold"),text="Delete",width=15,command=Deleteitem)
Add_button = Button(window,bg="white",fg="black",font=("arial",15,"bold"),text="Add",width=15,command=Additem)
NotesBox_listbox = Listbox(window,bg="red",fg="white",font=("arial",10,"bold"),width=80)


#placing
Save_button.place(x=375,y=25)
Entry_entry.place(x=275,y=150)
Open_button.place(x=20,y=300)
Delete_button.place(x=775,y=300)
Add_button.place(x=410,y=200)
NotesBox_listbox.place(x=210,y=300)



#
window.configure(bg="#E47520")
window.mainloop()