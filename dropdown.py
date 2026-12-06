import tkinter as tk
from tkinter import ttk

dictionary = {
    "fatherland": {"Hausa": "Ƙasar uba", "Igbo": "Ala nna", "Efik": "Obio", "Tiv": "Tar u dedoo", "Fulani": "Leydi"},
    "brother": {"Hausa": "Ɗan'uwa", "Igbo": "Nwanne nwoke", "Efik": "Eyen eka eren", "Tiv": "Ter", "Fulani": "Bamɗo"},
    "sister": {"Hausa": "Yar'uwa", "Igbo": "Nwanne nwanyị", "Efik": "Eyen eka anwan", "Tiv": "Ter", "Fulani": "Bamɗo"},
    "market": {"Hausa": "Kasuwa", "Igbo": "Ahịa", "Efik": "Urua", "Tiv": "Ityough", "Fulani": "Luumo"},
    "money": {"Hausa": "Kuɗi", "Igbo": "Ego", "Efik": "Okuk", "Tiv": "Mkaan", "Fulani": "Kudi"},
    "river": {"Hausa": "Kogi", "Igbo": "Osimiri", "Efik": "Inyan", "Tiv": "Ugbema", "Fulani": "Maayo"},
    "fire": {"Hausa": "Wuta", "Igbo": "Ọkụ", "Efik": "Ukot", "Tiv": "Inyaregh", "Fulani": "Yiite"},
    "sun": {"Hausa": "Rana", "Igbo": "Anyanwụ", "Efik": "Usen", "Tiv": "Yange", "Fulani": "Naange"},
    "moon": {"Hausa": "Wata", "Igbo": "Ọnwa", "Efik": "Offiong", "Tiv": "Ikyav", "Fulani": "Lewru"},
    "star": {"Hausa": "Tauraro", "Igbo": "Kpakpando", "Efik": "Mbre", "Tiv": "Ikyav", "Fulani": "Kawtal"},
    "tree": {"Hausa": "Itace", "Igbo": "Osisi", "Efik": "Etii", "Tiv": "Iva", "Fulani": "Lekki"},
    "farm": {"Hausa": "Gona", "Igbo": "Ugbo", "Efik": "Ufọk utom", "Tiv": "Ityough", "Fulani": "Naatirde"},
    "teacher": {"Hausa": "Malami", "Igbo": "Onye nkuzi", "Efik": "Ekpep owo", "Tiv": "Or kpaa", "Fulani": "Jannginoowo"},
    "student": {"Hausa": "Ɗalibi", "Igbo": "Nwa akwụkwọ", "Efik": "Eyen ufok nwed", "Tiv": "Or kpaa kwagh", "Fulani": "Jannguɗo"},
    "chair": {"Hausa": "Kujera", "Igbo": "Oche", "Efik": "Akpakaha", "Tiv": "Ityough", "Fulani": "Jooɗorde"},
    "table": {"Hausa": "Tebur", "Igbo": "Tebụl", "Efik": "Okpokoro", "Tiv": "Ityough", "Fulani": "Taabal"},
    "road": {"Hausa": "Hanya", "Igbo": "Okporo ụzọ", "Efik": "Usung", "Tiv": "Ikyor", "Fulani": "Laawol"},
    "rain": {"Hausa": "Ruwan sama", "Igbo": "Mmiri ozuzo", "Efik": "Edim", "Tiv": "Ushigh", "Fulani": "Ndiyam"},
    "happiness": {"Hausa": "Farin ciki", "Igbo": "Ọṅụ", "Efik": "Idara esit", "Tiv": "Dooshima", "Fulani": "Weltaare"},
    "peace": {"Hausa": "Zaman lafiya", "Igbo": "Udo", "Efik": "Emem", "Tiv": "Mimi", "Fulani": "Jam"}
}

root = tk.Tk()
root.title("Language Dictionary")
root.geometry("350x250")

tk.Label(root, text="Select Language").pack()

language = ttk.Combobox(root, values=["Hausa", "Igbo", "Efik", "Tiv", "Fulani"])
language.pack()

tk.Label(root, text="Enter English Word").pack()

word_entry = tk.Entry(root)
word_entry.pack()

result = tk.Label(root, text="Meaning will appear here")
result.pack()

def search_word():
    word = word_entry.get().lower()
    selected_language = language.get()

    for english_word, meanings in dictionary.items():
        if english_word == word:
            for lang, meaning in meanings.items():
                if lang == selected_language:
                    result.config(text=meaning)
                    return

    result.config(text="Word or language not found")

tk.Button(root, text="Search", command=search_word).pack()

root.mainloop()
