from tkinter import *
from tkinter.filedialog import askopenfilename,asksaveasfilename

window = Tk()
window.title('Solo text editor')
window.geometry('600x500')
window.rowconfigure(0,minsize=800,weight=1)
window.columnconfigure(1,minsize=800,weight=1)

def openfile():

    filepath = askopenfilename(
        filetypes=[("Text Files","*.Text"),("All Files","*.*")]
    )

    if not filepath:
        return
    
    txt_edit.delete(1.0, END)
    with open(filepath, 'r') as input_file:

        text = input_file.read()
        txt_edit.insert(END, text)
        input_file.close()
    window.title('Solo text editor - {}'.format(filepath))

def savefile():

    filepath = asksaveasfilename(
        defaultextension='txt',
        filetypes=[("Text Files","*.Text"),("All Files","*.*")]
    )

    if not filepath:
        return
    
    with open(filepath, 'w') as output_file:

        text = txt_edit.get(1.0,END)
        output_file.write(text)
    window.title('Solo text editor - {}'.format(filepath))

#widgets
txt_edit = Text(window)
fr_buttons = Frame(window,relief=RAISED,bd=2)
open_btn = Button(fr_buttons,text='Open',bd=2,command=openfile)
save_btn = Button(fr_buttons,text='Save as...',bd=2,command=savefile)

open_btn.grid(row=0,column=1,sticky='ew',padx=5,pady=2)
save_btn.grid(row=1,column=1,sticky='ew',padx=5)
fr_buttons.grid(row=0,column=0,sticky='ns')
txt_edit.grid(row=0,column=1,sticky='nsew')

window.mainloop()