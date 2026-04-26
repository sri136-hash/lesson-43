from tkinter import*

root=Tk() 
root.title("Main!")
root.geometry("400x300")

def topwin():
    top=Toplevel()
    top.title("Top Level!")
    top.geometry("180x100")

    l2=Label(top,text="This is the Top Level Window!")
    l2.pack()

    top.mainloop()

l=Label(root,text="This is the Root Window!")
btn=Button(root,text="Click here to open another window!",command=topwin)

l.pack()
btn.pack()

root.mainloop()

