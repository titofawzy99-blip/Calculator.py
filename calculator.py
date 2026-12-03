import tkinter as tk
import tkinter.ttk as ttk
from tkinter import messagebox
import sys

wn = tk.Tk()
wn.title('Calculator')
wn.geometry('500x500')
wn.maxsize(500, 500)
wn.minsize(500, 500)
wn.configure(background='#122742')

a = 0
b = 0
c = 0

def window():
    wn3 = tk.Toplevel(wn)
    wn3.title('Calculator')
    wn3.geometry('500x500')
    wn3.maxsize(500, 500)
    wn3.minsize(500, 500)
    wn3.configure(background='#122742')
    l4 = tk.Label(wn3, text='The Result is '+ str(round(c, 3)),  font=('Bernard MT Condensed', 25, 'bold'), background='#122742', foreground='#fac975')
    l4.place(x=20,y=50)
    b6 = tk.Button(wn3, text='Exit the Program', command=sys.exit, font=('Bernard MT Condensed', 25, 'bold'))
    b6.place(x=55,y=257)
    b9 = tk.Button(wn3, text='Back', command=wn3.destroy, font=('Bernard MT Condensed', 25, 'bold'))
    b9.place(x=55,y=360)

def add():
    global a, b, c
    c = a + b
    window()

def subtract():
    global a, b, c
    c = a - b
    window()

def multiply():
    global a, b, c
    c = a * b
    window()

def divide():
    try:
        global a, b, c
        c = a / b
        window()

    except ZeroDivisionError:
        messagebox.showerror("Error", "You cannot divide by 0 !!")


l1 = ttk.Label(wn, text='Enter The First Number:', font=('Bernard MT Condensed', 17, 'bold'), background='#122742', foreground='#fac975')
l1.place(x=10,y=10)

l2 = ttk.Label(wn, text='Enter The Second Number:', font=('Bernard MT Condensed', 17, 'bold'), background='#122742', foreground='#fac975')
l2.place(x=10,y=100)

n1_entry = ttk.Entry(wn, font=('Bradley Hand ITC', 22, 'bold'), width=20)
n1_entry.place(x=10,y=50)

n2_entry = ttk.Entry(wn, font=('Bradley Hand ITC', 22, 'bold'), width=20)
n2_entry.place(x=10,y=140)


def calc():
    global a, b, c
    try:
        a = float(n1_entry.get())
        b = float(n2_entry.get())
        wn2 = tk.Toplevel(wn)
        wn2.title('Calculator')
        wn2.geometry('500x500')
        wn2.maxsize(500, 500)
        wn2.minsize(500, 500)
        wn2.configure(background='#122742')

        l3 = tk.Label(wn2, text='Choose Operation: ', font=('Bernard MT Condensed', 25, 'bold'), background='#122742', foreground='#fac975')
        l3.place(x=125,y=50)

        b2 = tk.Button(wn2, text=' Add ', command=add, font=('Bernard MT Condensed', 20, 'bold'))
        b2.place(x=55, y=175)
        b3 = tk.Button(wn2, text='Subtract', command=subtract, font=('Bernard MT Condensed', 20, 'bold'))
        b3.place(x=300, y=175)
        b4 = tk.Button(wn2, text='Multiply', command=multiply, font=('Bernard MT Condensed', 20, 'bold'))
        b4.place(x=55, y=300)
        b5 = tk.Button(wn2, text='Divide', command=divide, font=('Bernard MT Condensed', 20, 'bold'))
        b5.place(x=300, y=300)
        b8 = tk.Button(wn2, text='Back', command=wn2.destroy, font=('Bernard MT Condensed', 20, 'bold'))
        b8.place(x=180, y=360)


    except ValueError:
        messagebox.showerror('Error', 'Please Enter numeric value!!')


b1 = tk.Button(wn, command=calc, text='Continue',font=('Bernard MT Condensed', 18, 'bold'))
b1.place(x=200,y=270)
b7 = tk.Button(wn, text='Exit the Program', command=sys.exit, font=('Bernard MT Condensed', 18, 'bold'))
b7.place(x=170, y=350)


wn.mainloop()