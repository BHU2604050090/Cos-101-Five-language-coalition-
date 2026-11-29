
# ENGLISH - FULFULDE TRANSLATOR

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

print("===== FULFULDE TRANSLATOR =====")
print("1. English to Fulfulde")
print("2. Fulfulde to English")

choice = input("Choose translation direction: ")

if choice == "1":
    word = input("Enter an English word: ")

    if word in fulfulde:
        print("Fulfulde translation:", fulfulde[word])
    else:
        print("Invalid entry! Word not found.")

elif choice == "2":
    word = input("Enter a Fulfulde word: ").strip().lower()

    translated = False

    for english, fulfulde_word in fulfulde.items():
        if fulfulde_word.lower() == word:
            print("English translation:", english)
            translated = True
            break

    if not translated:
        print("Invalid entry! Word not found.")

else:
    print("Invalid choice! Select 1 or 2.")
