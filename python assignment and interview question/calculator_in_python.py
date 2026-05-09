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
def modNumbers():
    res=int(e1.get())%int(e2.get())
    myText.set(res)
def pNumbers():
    res=int(e1.get())//int(e2.get())
    myText.set(res)
def powerNumbers():
    res=int(e1.get())*int(e2.get())
    myText.set(res)

                                      
ka = tk.Tk()
ka.title("Calculator_Project")
ka.geometry("700x500")

myText=StringVar()
Label(ka, text="First").grid(row=0, column=0)
e1 = Entry(ka)
e1.grid(row=0, column=1)

Label(ka,text="Second").grid(row=1,column=0)
e2 = Entry(ka)
e2.grid(row=1,column=1)
Label(ka,text="Result:").grid(row=3,column=0)
#result=Label(ka, text="", textvariable=myText).grid(row=3,column=1)

result = Entry(ka,textvariable=myText)
result.grid(row=3, column=1)

b = Button(ka, text="Add", command=addNumbers,width=10,bg="pink",fg='red')
b.grid(row=4, column=1)
 
b1 = Button(ka, text="Subtract", command=subNumbers,width=10,bg="pink",fg='red')
b1.grid(row=4, column=3,columnspan=2, rowspan=2, padx=5, pady=5)
b2 = Button(ka, text="Multiply", command=mulNumbers,width=10,bg="pink",fg='red')
b2.grid(row=4, column=5,columnspan=2, rowspan=2, padx=5, pady=5)
b3 = Button(ka, text="Divide", command=divNumbers,width=10,bg="pink",fg='red')
b3.grid(row=4, column=7,columnspan=2, rowspan=2, padx=5, pady=5)
b4 = Button(ka, text="modulo", command=modNumbers,width=10,bg="pink",fg='red')
b4.grid(row=4, column=9,columnspan=2, rowspan=2, padx=5, pady=5)
b5 = Button(ka, text="nopoint", command=pNumbers,width=10,bg="pink",fg='red')
b5.grid(row=4, column=11,columnspan=2, rowspan=2, padx=5, pady=5)
b6 = Button(ka, text="power", command=powerNumbers,width=10,bg="pink",fg='red')
b6.grid(row=4, column=13,columnspan=2, rowspan=2, padx=5, pady=5)


tk.mainloop()
 






