import pandas as pd
from tkinter import *

loc = 'students_data.csv'
file_name = 'students_data.csv'
data = pd.read_csv(file_name)
heads = list(data.head(0))

root = Tk()

labe_1 = Label(root, text='Main Window').grid(row=0, column=0)
head_1 = Label(root, text=heads).grid(row=1, column=0)

button_1 = Button(root, text='click me')

root.mainloop()

