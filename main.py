from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("denomination  counter")
root.configure(bg='light blue')
root.geometry("450x600")
label=Label(root,bg='light blue')
label.place(x=100,y=20)
label=Label(root,
            text="hey users welcome to denomination counter application",
            bg="light blue")
label.place(relx=0.5,y=340,anchor=CENTER)
def msg():
    MsgBox=messagebox.showinfo(
        "Alert","do you do u want to calculate denomination count")
    if MsgBox=="ok":
        topwin()
button1=Button(root,
              text='lets get started',
              command=msg,
              bg='brown',
              fg='white')
button1.place(x=200,y=360)
def topwin():
    top=Toplevel()
    top.title("denomination title")
    top.configure(bg='light grey')
    top.geometry("600x350+50+50")
    label=Label(top,label="enter your amount",bg='light grey')
    entry=Entry(top)
    lbl= Label(top,text='here are number of notes for each denominator',bg='light grey')
    l1=Label(top,text='2000',bg='light grey')
    l2=Label(top,text='500',bg='light grey')
    l3=Label(top,text='100',bg='light grey')
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
    def calculator():
        try:
            global amount
            amount=int(entry.get())
            note2000=amount // 2000
            amount%=2000
            note500=amount // 500
            amount%=500
            note100=amount // 2000
            amount%=100
            t1.delete(0,END)
            t2.delete(0,END)
            t3.delete(0,END)
            t1.insert(END,str(note2000))
            t2.insert(END,str(note500))
            t3.insert(END,str(note100))
        except ValueError:
            messagebox.showerror("error! Enter valid a number")
    btn=Button(top,Text='calculator',command=calculator,bg='brown',fg='white')
    label.place(x=230,y=50)
    entry.place(x=200,y=80)
    btn.place(x=240,y=120)
    lbl.place(x=140,y=170)
    l1.place(x=180,y=200)
    l2.place(x=180,y=230)
    l3.place(x=180,y=260)
    t1.place(x=270,y=200)
    t2.place(x=270,y=230)
    t3.place(x=270,y=260)
    top.mainloop()
root.mainloop()