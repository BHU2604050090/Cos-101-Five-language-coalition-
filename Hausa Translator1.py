
# ENGLISH - HAUSA TRANSLATOR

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

print("===== HAUSA TRANSLATOR =====")
print("1. English to Hausa")
print("2. Hausa to English")

choice = input("Choose translation direction"": ")

if choice == "1":
    word = input("Enter an English word: ")

    if word in hausa:
        print("Hausa translation:", hausa[word])
    else:
        print("Invalid entry! Word not found.")

elif choice == "2":
    word = input("Enter a Hausa word: ").strip().lower()

    translated = False

    for english, hausa_word in hausa.items():
        if hausa_word.lower() == word:
            print("English translation:", english)
            translated = True
            break

    if not translated:
        print("Invalid entry! Word not found.")

else:
    print("Invalid choice! Select 1 or 2.")
