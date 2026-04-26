from tkinter import *

window =  Tk()
window.title("Калькулятор")
window.geometry("400x500")

def calc(x):
    if x == "C":
        lbl["text"] = ""

    elif x == "=":
        t = lbl["text"]
        lbl["text"] = f"{t} = {eval(t)}"
    else:
        lbl["text"] += x

for c in range(4):
    window.columnconfigure(index = c,weight=1)
for r in range(6):
    window.rowconfigure(index = r,weight=1)

lbl = Label(window, text = "", font = ("Arial",14))
lbl.grid(row = 0, column = 0, columnspan = 4, sticky =  NSEW)

button_text = ["+","-","*","/",
               "7","8","9","0",
               "4","5","6","C",
               "1","2","3","=",
               "%","//",",","**"
               ]

row = 1
col = 0
for i in button_text:
    Button(window,text = i, font = ("Arial",14), command = lambda x=i: calc(x)).grid(row = row,column = col, sticky = NSEW)
    col +=1
    if col > 3:
        row += 1
        col = 0

mainloop()