import tkinter as tk
from tkinter import *
 
def addNumbers():
    #res=int(e1.get())+int(e2.get())
    n1=int(e1.get())
    n2=int(e2.get())
    res=n1+n2
    myText.set(res)
def subNumbers():
    res=int(e1.get())-int(e2.get())
    myText.set(res)
def mulNumbers():
    res=int(e1.get())*int(e2.get())
    myText.set(res)
def divNumbers():
    res=int(e1.get())/int(e2.get())
    myText.set(res)
def moduloNumbers():
    res=int(e1.get())%int(e2.get())
    myText.set(res)
 
master = tk.Tk()
master.title("Calculator")
master.geometry("700x500")

myText=StringVar()
Label(master, text="First").grid(row=0, column=0)
e1 = Entry(master)
e1.grid(row=0, column=1)

Label(master, text="Second").grid(row=1, column=0)
e2 = Entry(master)
e2.grid(row=1, column=1)
Label(master, text="Result:").grid(row=3, column=0)
#result=Label(master, text="", textvariable=myText).grid(row=3,column=1)
 
result = Entry(master,textvariable=myText)
result.grid(row=3, column=1)

 
b = Button(master, text="Add", command=addNumbers,width=10,bg="pink",fg='red')
b.grid(row=4, column=1,columnspan=2, rowspan=2, padx=5, pady=5)
 
b1 = Button(master, text="Subtract", command=subNumbers,width=10,bg="pink",fg='red')
b1.grid(row=4, column=3,columnspan=2, rowspan=2, padx=5, pady=5)
b2 = Button(master, text="Multiply", command=mulNumbers,width=10,bg="pink",fg='red')
b2.grid(row=4, column=5,columnspan=2, rowspan=2, padx=5, pady=5)
b3 = Button(master, text="Divide", command=divNumbers,width=10,bg="pink",fg='red')
b3.grid(row=4, column=7,columnspan=2, rowspan=2, padx=5, pady=5)
b4 = Button(master, text="modulo", command=moduloNumbers,width=10,bg="pink",fg='red')
b4.grid(row=4, column=9,columnspan=2, rowspan=2, padx=5, pady=5)



 
tk.mainloop()
 
