import tkinter

w=tkinter.Tk()
w.geometry("500x500")
l1=tkinter.Label(w,text="First Name : Ram prakash",bd=2,bg="yellow",font=("Times Sans",30))
l1.pack(fill="x")
l2=tkinter.Label(w,text="label2",bd=2,bg="red",font=("arial",30))

l2.pack(fill="x",expand=True)

w.mainloop()
