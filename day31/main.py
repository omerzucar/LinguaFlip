from tkinter import *
import random
from tkinter import messagebox
import pandas
import csv
import os

BACKGROUND_COLOR = "#B1DDC6"
current_card = {}
to_learn = []
current_file = "data/words_to_learn.csv"

try:
    data = pandas.read_csv("data/words_to_learn.csv")
except (FileNotFoundError, pandas.errors.EmptyDataError):
    from word_data import data as original_data

    to_learn = original_data
else:
    to_learn = data.to_dict(orient="records")


def next_card():
    global current_card


    if len(to_learn) == 0:
        messagebox.showinfo(title="Congratulations!", message="You have done all words in the list!")
        return

    current_card = random.choice(to_learn)
    canvas.itemconfig(card_title, text="English", fill="black")
    canvas.itemconfig(card_word, text=current_card["English"], fill="black")
    canvas.itemconfig(card_background, image=card_front_image)


def flip_card(event=None):
    canvas.itemconfig(card_title, text="Turkish", fill="white")
    canvas.itemconfig(card_word, text=current_card["Turkish"], fill="white")
    canvas.itemconfig(card_background, image=card_back_image)


def is_known():
    if len(to_learn) == 0:
        return

    if current_card in to_learn:
        to_learn.remove(current_card)

        data = pandas.DataFrame(to_learn)
        data.to_csv(current_file, index=False)

    next_card()


def is_unknown():
    if len(to_learn) == 0:
        return

    if current_file == "data/words_to_learn.csv":
        folder_path = "data/unknowns.csv"
        is_there_folder = os.path.exists(folder_path)

        with open(folder_path, mode="a", newline="", encoding="utf-8") as file:
            fieldnames = ["English", "Turkish"]
            writer = csv.DictWriter(file, fieldnames=fieldnames)

            if not is_there_folder:
                writer.writeheader()

            writer.writerow(current_card)

    next_card()

def load_unknowns():
    global to_learn, current_file
    try:
        data = pandas.read_csv("data/unknowns.csv")
    except (FileNotFoundError, pandas.errors.EmptyDataError):
        messagebox.showinfo(title="Info", message="No words you don't know yet have been saved!")
    else:
        new_list = data.to_dict(orient="records")

        if len(new_list) == 0:
            messagebox.showinfo(title="Info", message="Your unknowns list is currently empty!")
        else:
            to_learn = new_list
            current_file = "data/unknowns.csv"
            next_card()
            messagebox.showinfo(title="Congratulations", message="Switched to the deck of words you don't know!")

# User Interface
window = Tk()
window.title("LinguaFlip")
window.resizable(width=False, height=False)
window.config(padx=50, pady=50, bg=BACKGROUND_COLOR)

canvas = Canvas(window, width=800, height=526)
card_front_image = PhotoImage(file="card_front.png")
card_back_image = PhotoImage(file="card_back.png")
card_background = canvas.create_image(400, 263, image=card_front_image)
card_title = canvas.create_text(400, 150, text="Title", font=("Arial", 40, "italic"))
card_word = canvas.create_text(400, 263, text="word", font=("Arial", 60, "bold"))
canvas.config(bg=BACKGROUND_COLOR, highlightthickness=0)
canvas.grid(row=0, column=0, columnspan=2)

canvas.bind("<Button-1>", flip_card)

cross_image = PhotoImage(file="wrong.png")
unknown_button = Button(image=cross_image, highlightthickness=0, command=is_unknown)
unknown_button.grid(row=1, column=0)

check_image = PhotoImage(file="right.png")
known_button = Button(image=check_image, highlightthickness=0, command=is_known)
known_button.grid(row=1, column=1)

study_unknowns_button = Button(text="Study what you don't know.", font=("Arial", 14, "bold"), command=load_unknowns)
study_unknowns_button.grid(row=2, column=0, columnspan=2, pady=20)

next_card()

window.mainloop()
