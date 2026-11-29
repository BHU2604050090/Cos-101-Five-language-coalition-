
# ENGLISH - IGBO TRANSLATOR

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

print("===== IGBO TRANSLATOR =====")
print("1. English to Igbo")
print("2. Igbo to English")

choice = input("Choose translation direction: ")

if choice == "1":
    word = input("Enter an English word: ")

    if word in igbo:
        print("Igbo translation:", igbo[word])
    else:
        print("Invalid entry! Word not found.")

elif choice == "2":
    word = input("Enter an Igbo word: ").strip().lower()

    translated = False

    for english, igbo_word in igbo.items():
        if igbo_word.lower() == word:
            print("English translation:", english)
            translated = True
            break

    if not translated:
        print("Invalid entry! Word not found.")

else:
    print("Invalid choice! Select 1 or 2.")
