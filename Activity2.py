from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk

root=Tk()
root.title("Denomination Counter")
root.configure(bg="light blue")
root.geometry("650x400")

uplod=Image.open("app_img.jpg")
uplod=uplod.resize((300,300))
image=ImageTk.PhotoImage(uplod)

lable=Label(root,image=image,bg="light blue")
lable.place(x=180,y=20)

Label1=Label(
    root,
    text="Hey User!Welcome to Denomination Counter Application.",
    bg="light blue"
)
Label1.place(relx=0.5,y=340,anchor=CENTER)

def msg():
    MsgBox=messagebox.showinfo(
        "Alert",
        "Do you want to calculate the denomination count?"
    )

    if MsgBox=="ok":
        topwin()

button1=Button(
    root,
    text="Lets get started!",
    command=msg,
    bg="brown",
    fg="white"
)
button1.place(x=260,y=360)

def topwin():
    top=Toplevel()
    top.title("Denomination Calulator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")