from tkinter import *
from tkinter import messagebox


from PIL import ImageTk, Image
import sqlite3
import os
root = Tk()
root.geometry('1366x768')
root.title("Lane Line Detection")


canv = Canvas(root, width=1366, height=768, bg='white')
canv.grid(row=2, column=3)
img = Image.open('back1.png')
photo = ImageTk.PhotoImage(img)
canv.create_image(1,1, anchor=NW, image=photo)

def readimage():


            os.system('python lanedet.py')


def rmask():

    os.system('python lanedet1.py')

def roi():

        os.system('python lanedet2.py')
def lanedet():

    os.system('python lanedet3.py')
Button(root, text='Read Image', width=20, bg='white', fg='black', command=readimage).place(x=1100, y=300)
Button(root, text='Region Masked Image ', width=20, bg='white', fg='black', command=rmask).place(x=1100, y=350)
Button(root, text='Region of Interest ', width=20, bg='white', fg='black', command=roi).place(x=1100, y=400)
Button(root, text='Lane Detection', width=20, bg='white', fg='black', command=lanedet).place(x=1100, y=450)
root.mainloop()
