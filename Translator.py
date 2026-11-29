# Nigerian Language Translator

languages = {
    "1": "Hausa",
    "2": "Igbo",
    "3": "Cross River (Efik)",
    "4": "Tiv",
    "5": "Fulani (Fulfulde)"
}

# English words and their translations

translations = {

    "Hausa": {
        "water": "ruwa",
        "food": "abinci",
        "house": "gida",
        "book": "littafi",
        "hello": "sannu"
    },

    "Igbo": {
        "water": "mmiri",
        "food": "nri",
        "house": "ụlọ",
        "book": "akwụkwọ",
        "hello": "ndewo"
    },

    "Cross River (Efik)": {
        # Add 20 English words and their Efik translations here
    },

    "Tiv": {
        # Add 20 English words and their Tiv translations here
    },

    "Fulani (Fulfulde)": {
        # Add 20 English words and their Fulfulde translations here
    }
}


print("WELCOME TO NIGERIAN LANGUAGE TRANSLATOR")

print("\nSelect a language:")

for number, language in languages.items():
    print(number + ". " + language)

choice = input("\nEnter your language choice (1-5): ")

if choice in languages:

    selected_language = languages[choice]

    print("\nYou selected:", selected_language)

    word = input("Enter an English word: ").lower().strip()

    if word in translations[selected_language]:

        print("Translation:",
              translations[selected_language][word])

    else:
        print("Sorry, this word is not available.")

else:
    print("Invalid selection. Please choose between 1 and 5.")
