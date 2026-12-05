import tkinter as tk
from tkinter import ttk

yoruba = {
    "Hello": "Bawo",
    "Good morning": "E kaaro",
    "Good afternoon": "E kaasan",
    "Good evening": "E ku ale",
    "Thank you": "E se",
    "Please": "Jowo",
    "Yes": "Bee ni",
    "No": "Bee ko",
    "Water": "Omi",
    "Food": "Ounje",
    "Father": "Baba",
    "Mother": "Iya",
    "Child": "Omo",
    "House": "Ile",
    "Sun": "Oorun",
    "Moon": "Osupa",
    "Fire": "Ina",
    "Book": "Iwe",
    "Friend": "Ore",
    "Love": "Ife"
}

igbo = {
    "Hello": "Ndewo",
    "Good morning": "Ututu oma",
    "Good afternoon": "Ehihie oma",
    "Good evening": "Mgbede oma",
    "Thank you": "Daalu",
    "Please": "Biko",
    "Yes": "Ee",
    "No": "Mba",
    "Water": "Mmiri",
    "Food": "Nri",
    "Father": "Nna",
    "Mother": "Nne",
    "Child": "Nwa",
    "House": "Ulo",
    "Sun": "Anyanwu",
    "Moon": "Onwa",
    "Fire": "Oku",
    "Book": "Akwukwo",
    "Friend": "Enyi",
    "Love": "Ihunanya"
}

edo = {
    "Hello": "Koyo",
    "Good morning": "E ku aaro",
    "Good afternoon": "E ku osan",
    "Good evening": "E ku ale",
    "Thank you": "O ghe",
    "Please": "Gha khian",
    "Yes": "E",
    "No": "Iye",
    "Water": "Emwin",
    "Food": "Evbare",
    "Father": "Ede",
    "Mother": "Eye",
    "Child": "Omo",
    "House": "Egen",
    "Sun": "Ekhu",
    "Moon": "Ekho",
    "Fire": "Ekhi",
    "Book": "Evbo",
    "Friend": "Egbon",
    "Love": "Omwan"
}

fulfulde = {
    "Hello": "A jaaraama",
    "Good morning": "Jam waali",
    "Good afternoon": "Jam nyal",
    "Good evening": "Jam hiiri",
    "Thank you": "Jaraama",
    "Please": "Tiidno",
    "Yes": "Eey",
    "No": "Ala",
    "Water": "Ndiyam",
    "Food": "Naamri",
    "Father": "Baaba",
    "Mother": "Yaaye",
    "Child": "Biido",
    "House": "Suudu",
    "Sun": "Naange",
    "Moon": "Lewru",
    "Fire": "Jayngol",
    "Book": "Deftere",
    "Friend": "Suka",
    "Love": "Yidde"
}

hausa = {
    "Hello": "Sannu",
    "Good morning": "Ina kwana",
    "Good afternoon": "Ina wuni",
    "Good evening": "Barka da yamma",
    "Thank you": "Na gode",
    "Please": "Don Allah",
    "Yes": "Eh",
    "No": "A'a",
    "Water": "Ruwa",
    "Food": "Abinci",
    "Father": "Uba",
    "Mother": "Uwa",
    "Child": "Yaro",
    "House": "Gida",
    "Sun": "Rana",
    "Moon": "Wata",
    "Fire": "Wuta",
    "Book": "Littafi",
    "Friend": "Aboki",
    "Love": "Kauna"
}

languages = {
    "Yoruba" : yoruba,
    "Igbo" : igbo,
    "Edo" : edo,
    "Fulfude" : fulfulde,
    "Hausa" : hausa,
}

def translate():
    language = language_choice.get()
    word = word_entry.get()

    if word == "":
        result_label.config(
            text="Please enter an english word"
        )

    elif language =="":
        result_label.config(
            text="Please select a language"
        )

    else:
        selected_dictionary = languages[language]

    if word in selected_dictionary:
        result_label.config(
            text="Translation:" + selected_dictionary[word]
        )

    else:
        result_label.config(
            text="Word not found in the dictionary."
        )

window = tk.Tk()
window.title("Language Translator")
window.geometry("500x500")

heading = tk.Label(window, text="Language Translator")
heading.pack(pady=18)

language_label = tk.Label(window, text="Language:")
language_label.pack(pady=5)

language_choice = ttk.Combobox(window, values=list(languages.keys()), state="readonly",width=25)
language_choice.pack(pady=5)

input_label = tk.Label(window, text="Enter the word you would like to translate:")
input_label.pack(pady=11)

word_entry = tk.Entry(window, width=25)
word_entry.pack(pady=5)

translate_button = tk.Button(window, text="Translate", command=translate)
translate_button.pack(pady=20)

result_label = tk.Label(window, text="Result:")
result_label.pack(pady=10)

window.mainloop()
