from tkinter import *

t = 0


def set_timer():
    global t
    t = t + int(e1.get())
    return t


def countdown():
    global t
    if t > 0:
        l1.config(text=t)
        t = t - 1
        l1.after(1000, countdown)
    elif t == 0:
        print("end")
        l1.config(text="GO")


root = Tk()

root.geometry("220x200")

l1 = Label(root, font="times 30")
#l1.grid(row=2, column=4)               \\This gives the exact location for the grid
l1.pack()                               #This keeps the subject in the center

times = StringVar()
e1 = Entry(root, textvariable=times)
#e1.grid(row=4, column=4)
e1.pack()

b1 = Button(root, text="SET", width=20, command=set_timer)
#b1.grid(row=5, column=4, padx=20)
b1.pack()

b2 = Button(root, text="START", width=20, command=countdown)
#b2.grid(row=6, column=4, padx=20)
b2.pack()

root.mainloop()