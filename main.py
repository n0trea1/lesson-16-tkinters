from tkinter import *

window = Tk()
window.title('Tkinter Sample Window')
window.geometry('800x800')
l=Label(text="hello",fg="blue",bg="orange",height=4, width=10)
l.pack()

b=Button(text="click me")
b.pack()

e=Entry(fg="red",bg="yellow" ,width=10)
e.pack()

frame = Frame(master=window, relief=RAISED, borderwidth=5)
frame.pack()
label = Label(master=frame, text='Sample Frame')
label.pack()

textbox = Text(fg='green', bg='yellow')
textbox.pack()


window.mainloop()