
# ENGLISH - YORUBA TRANSLATOR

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

print("===== YORUBA TRANSLATOR =====")
print("1. English to Yoruba")
print("2. Yoruba to English")

choice = input("Choose translation direction: ")

if choice == "1":
    word = input("Enter an English word: ")

    if word in yoruba:
        print("Yoruba translation:", yoruba[word])
    else:
        print("Invalid entry! Word not found.")

elif choice == "2":
    word = input("Enter a Yoruba word: ").strip().lower()

    translated = False

    for english, yoruba_word in yoruba.items():
        if yoruba_word.lower() == word:
            print("English translation:", english)
            translated = True
            break

    if not translated:
        print("Invalid entry! Word not found.")

else:
    print("Invalid choice! Select 1 or 2.")
