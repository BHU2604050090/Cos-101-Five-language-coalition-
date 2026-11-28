
# ENGLISH - EDO TRANSLATOR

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

print("===== EDO TRANSLATOR =====")
print("1. English to Edo")
print("2. Edo to English")

choice = input("Choose translation direction: ")

if choice == "1":
    word = input("Enter an English word: ")

    if word in edo:
        print("Edo translation:", edo[word])
    else:
        print("Invalid entry! Word not found.")

elif choice == "2":
    word = input("Enter an Edo word: ").strip().lower()

    translated = False

    for english, edo_word in edo.items():
        if edo_word.lower() == word:
            print("English translation:", english)
            translated = True
            break

    if not translated:
        print("Invalid entry! Word not found.")

else:
    print("Invalid choice! Select 1 or 2.")
