from tkinter import *
window = Tk()
window.geometry("500x500")
window.title("Addres book")
window.configure(bg="#2F2D2D")

Addressbook_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="My Address Book",font=("Courier New",13,"bold"))
FileList_listbox = Listbox(window,fg="#80AFB9",bg="#2F2D2D",font=("arial",12,"bold")) 
Name_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="Name:",font=("Hack",12,"bold"))
Name_entry = Entry(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),width=13)
Address_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="Address:",font=("Hack",12,"bold"))
Address_entry = Entry(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),width=13)
Mobile_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="Mobile:",font=("Hack",12,"bold"))
Mobile_entry = Entry(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),width=13)
Email_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="Email:",font=("Hack",12,"bold"))
Email_entry = Entry(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),width=13)
Birthday_label = Label(window,fg="#80AFB9",bg="#2F2D2D",text="Birthday:",font=("Hack",12,"bold"))
Birthday_entry = Entry(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),width=13)
AddUp_button = Button(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),text="Add/Update")
Edit_button = Button(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),text="Edit")
Delete_button = Button(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),text="Delete")
Save_button = Button(window,fg="#80AFB9",bg="#2F2D2D",font=("Courier New",12,"bold"),text="save",width=20)

Save_button.place(x=250,y=450)
Edit_button.place(x=30,y=385)
Delete_button.place(x=230,y=385)
AddUp_button.place(x=370,y=375)
Address_label.place(x=280,y=175)
Mobile_label.place(x=280,y=225)
Mobile_entry.place(x=350,y=225)
Email_label.place(x=280,y=275)
Email_entry.place(x=350,y=275)
Birthday_label.place(x=280,y=325)
Birthday_entry.place(x=350,y=325)


Addressbook_label.place(x=75,y=100)
Address_entry.place(x=355,y=175)
Name_label.place(x=280,y=125)
Name_entry.place(x=350,y=125)
FileList_listbox.place(x=75,y=175)






window.mainloop()