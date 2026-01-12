from tkinter import *
window = Tk()
window.title("Password Generator")
window.geometry("400x300")

Text(text = "the password is :", fg = "black", bg = "white", height = 2, width = 30)

for i in range(8):  
print(random.randint(0, 9), end = '')

label.pack()