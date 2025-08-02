from tkinter import *
from tkinter import messagebox
win=Tk()
win.geometry("400x400")
win.title("login form")
win.config(bg="wheat")
txt1=StringVar()
txt2=StringVar()
def save():
    name=txt1.get()
    password=txt2.get()
    if(name=="admin" and password=="Csc@2025"):
        messagebox.showerror("this message says",name)
        messagebox.showwarning("message",password)
        print("the user name is",name)
        print("your password is",password)
    else:
        messagebox.showerror("Error","invalid username and password")
        print("invalid username and password")
def clear():
    txt1.set("")
    txt2.set("")
    
l1=Label(win,text="username:",bg="wheat")
l1.grid(row=20,column=50,ipadx=10,ipady=20)
e1=Entry(win,bd=5,textvariable=txt1)
e1.grid(row=20,column=80)
l2=Label(win,text="password:",bg="wheat")
l2.grid(row=30,column=50,ipadx=10,ipady=20)
e2=Entry(win,bd=5,show="*",textvariable=txt2)
e2.grid(row=30,column=80)
b1=Button(win,text="submit",width=10,bg="green",fg="white",command=save)
b2=Button(win,text="reset",width=10,bg="green",fg="white",command=clear)
b1.grid(row=50,column=50)
b2.grid(row=50,column=80)
win.mainloop()

#----------------------------------------------------------------------------------
#entry with function
'''from tkinter import *
win=Tk()
win.geometry("500x500")
win.title("entry with function")


def value():
    data=entry.get()
    lab1=Label(win,text=data,bg="blue",fg="white",width=30)
    lab1.pack()
    print(data)

def clear():
    entry.delete(0,END)
    
entry=Entry(win,width=20,selectbackground="black",selectforeground="yellow",bg="salmon",fg="white")
btn1=Button(win,width=10,text="submit",command=value,relief=SUNKEN,bg="indigo",fg="white",font=("arial",20,"bold"))
btn2=Button(win,width=10,text="clear",command=clear,relief=SUNKEN,bg="indigo",fg="white",font=("arial",20,"bold"))
entry.pack()
btn1.pack()
btn2.pack()
win.mainloop()'''



