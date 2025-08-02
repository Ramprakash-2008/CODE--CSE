from tkinter import *
from tkinter import ttk
root = Tk()
root.title("Combobox Example")
root.geometry('300x300')

combo = ttk.Combobox(root, values=["january", "febrary", "march", "april", "may","june","july","august","september","october","november","december"],)
combo.pack()

# def option_selected(event):
#    selected_option = combo.get()
#    print("You selected:", selected_option)
# combo.bind("<<ComboboxSelected>>", option_selected)
root.mainloop()
