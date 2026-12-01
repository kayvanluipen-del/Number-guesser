from tkinter import *
import tkinter.font as font
import tkinter.messagebox
import random
import math
Guess = Tk()
Guess.title("guesser")
Guess.geometry("600x600")

def confirm_name():
    my_name = name_input.get()
    tkinter.messagebox.showinfo(
        "Name" ,
        "Well "+ my_name + ", I am thinking of a number between 1-20."
    )

def confirm_number():
    guess_number=number_input.get()
    guess_number.int(guess_number)
    if guess_number > computer_number:
        tkinter.messagebox.showinfo("high", "to high. Guess lower.")
    elif guess_number < computer_number:
        tkinter.messagebox.showinfo("low", "to low. Guess higher.")
    elif guess_number == computer_number:
        tkinter.messagebox.showinfo("Correct", "You guesst correct")
    

computer_number = random.randint(1,20)

title_label = Label(text="Welkcome to the guess game",fg="black",font=font.Font(size=20))
title_label.pack()

name_label = Label(text="What is ur name?",fg="black")
name_label.pack()

name_input = Entry()
name_input.pack()


ok_button = Button(text="ok",bg="red",fg="black",font=font.Font(size=12),command=confirm_name)
ok_button.pack()

label_guess = Label(text="Take a guess.")
label_guess.pack()

number_input = Entry()
number_input.pack()



##Check_number.pack()

Guess.mainloop()