import tkinter as tk
window=tk.Tk()
window.geometry("720x720")
window.configure(bg="black")
entry=tk.Entry(window,width=25,font=("Segoe UI",25))
entry.pack(pady=10)
def press(value):
    entry.insert(tk.END,value)
def clear():
    entry.delete(0,tk.END)
def calculate():
    try:
        expression=entry.get()
        result=eval(expression)
        entry.delete(0,tk.END)
        entry.insert(tk.END,result)
    except ZeroDivisionError:
        entry.delete(0,tk.END)
        entry.insert(tk.END,"division by zero error")

button_style={"width":20,"height":5}
bt_frame=tk.Frame(window)
bt_frame.pack(pady=10)
tk.Button(bt_frame,text="1",bg="lightblue",**button_style,command=lambda:press("1")).grid(row=0,column=0)
tk.Button(bt_frame,text="2",bg="lightblue",**button_style,command=lambda:press("2")).grid(row=0,column=1)
tk.Button(bt_frame,text="3",bg="lightblue",**button_style,command=lambda:press("3")).grid(row=0,column=2)
tk.Button(bt_frame,text="4",bg="lightblue",**button_style,command=lambda:press("4")).grid(row=1,column=0)
tk.Button(bt_frame,text="5",bg="lightblue",**button_style,command=lambda:press("5")).grid(row=1,column=1)
tk.Button(bt_frame,text="6",bg="lightblue",**button_style,command=lambda:press("6")).grid(row=1,column=2)
tk.Button(bt_frame,text="7",bg="lightblue",**button_style,command=lambda:press("7")).grid(row=2,column=0)
tk.Button(bt_frame,text="8",bg="lightblue",**button_style,command=lambda:press("8")).grid(row=2,column=1)
tk.Button(bt_frame,text="9",bg="lightblue",**button_style,command=lambda:press("9")).grid(row=2,column=2)
tk.Button(bt_frame,text="0",bg="lightblue",**button_style,command=lambda:press("0")).grid(row=3,column=0)
tk.Button(bt_frame,text="=",bg="lightblue",**button_style,command=calculate).grid(row=3,column=1)
tk.Button(bt_frame,text="cls",bg="lightblue",**button_style,command=clear).grid(row=3,column=2)
tk.Button(bt_frame,text="+",bg="lightblue",**button_style,command=lambda:press("+")).grid(row=4,column=0)
tk.Button(bt_frame,text="*",bg="lightblue",**button_style,command=lambda:press("*")).grid(row=4,column=1)
tk.Button(bt_frame,text="-",bg="lightblue",**button_style,command=lambda:press("-")).grid(row=4,column=2)
tk.Button(bt_frame,text="/",bg="lightblue",**button_style,command=lambda:press("/")).grid(row=5,column=1)

window.mainloop()
