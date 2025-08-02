from tkinter import *
from tkinter.font import Font

w=Tk()
w.geometry("300x500")
w.title("button widget")
def one():
    print ("one button is clicked")
    B1lab=Label(w,text="button one is clicked",fg="cyan",font=myfont)
    B1lab.pack()
    
def two():
    print("two button is clicked")
    B2lab=Label(w,text="button two is clicked",fg="pink",font=myfont)
    B2lab.pack()

myfont=Font(family="arial",size=20,weight="bold",slant="roman",underline=1)
b1=Button(w,text="ONE",bg="purple",fg="white",command=one,padx=10,pady=10,width=10,font=myfont,activebackground="red",activeforeground="black")
b2=Button(w,text="TWO",bg="yellow",fg="white",command=two,padx=10,pady=10,width=10,font=myfont,activebackground="orange",activeforeground="black")
b1.pack(side=LEFT,fill=X)
b2.pack(side=LEFT,fill=X)
w.mainloop()
#-----------------------------------------------------------------------------------------


