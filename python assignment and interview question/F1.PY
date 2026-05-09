from tkinter import *
from tkinter import messagebox

def validate():
    firstname1=entryfname.get()
    lastname1=entrylname.get()
    
    if( firstname1=="" or lastname1==""):
        messagebox.showinfo('invaild  message alert',"field confirm")
    elif(firstname1!="abhay" or lastname1!="matpal"):
           messagebox.showinfo('wrong',"invaid name")
    else:
               messagebox.showinfo('correct name',"ur form submitted")
               
               
            
win=Tk()
firstname =Label(win,text="First Name", width=20,font=("bold",10))
#firstname.place(x=80,y=60)
firstname.grid(row = 1, column = 0)  
entryfname=Entry(win)
#entryfname.place(x=240,y=60)
entryfname.grid(row = 1, column = 1) 

lastname =Label(win,text="Last Name", width=20,font=("bold",10))
#lastname.place(x=80,y=90)
lastname.grid(row = 2, column = 0)  

entrylname=Entry(win)
#entrylname.place(x=240,y=90)
entrylname.grid(row = 2, column = 1)

Button(win, text='Submit' , width=10,bg="black",fg='white', command=validate).grid(row = 15, column = 1)

win.mainloop()
