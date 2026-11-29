

dictionary = {
    "fatherland": {
        "Hausa": "Ƙasar uba",
        "Igbo": "Ala nna",
        "Efik": "Obio",
        "Tiv": "Tar u dedoo",
        "Fulani": "Leydi"
    },
    "brother": {
        "Hausa": "Ɗan'uwa",
        "Igbo": "Nwanne nwoke",
        "Efik": "Eyen eka eren",
        "Tiv": "Ter",
        "Fulani": "Bamɗo"
    },
    "sister": {
        "Hausa": "Yar'uwa",
        "Igbo": "Nwanne nwanyị",
        "Efik": "Eyen eka anwan",
        "Tiv": "Ter",
        "Fulani": "Bamɗo"
    },
    "market": {
        "Hausa": "Kasuwa",
        "Igbo": "Ahịa",
        "Efik": "Urua",
        "Tiv": "Ityough",
        "Fulani": "Luumo"
    },
    "money": {
        "Hausa": "Kuɗi",
        "Igbo": "Ego",
        "Efik": "Okuk",
        "Tiv": "Mkaan",
        "Fulani": "Kudi"
    },
    "river": {
        "Hausa": "Kogi",
        "Igbo": "Osimiri",
        "Efik": "Inyan",
        "Tiv": "Ugbema",
        "Fulani": "Maayo"
    },
    "fire": {
        "Hausa": "Wuta",
        "Igbo": "Ọkụ",
        "Efik": "Ukot",
        "Tiv": "Inyaregh",
        "Fulani": "Yiite"
    },
    "sun": {
        "Hausa": "Rana",
        "Igbo": "Anyanwụ",
        "Efik": "Usen",
        "Tiv": "Yange",
        "Fulani": "Naange"
    },
    "moon": {
        "Hausa": "Wata",
        "Igbo": "Ọnwa",
        "Efik": "Offiong",
        "Tiv": "Ikyav",
        "Fulani": "Lewru"
    },
    "star": {
        "Hausa": "Tauraro",
        "Igbo": "Kpakpando",
        "Efik": "Mbre",
        "Tiv": "Ikyav",
        "Fulani": "Kawtal"
    },
    "tree": {
        "Hausa": "Itace",
        "Igbo": "Osisi",
        "Efik": "Etii",
        "Tiv": "Iva",
        "Fulani": "Lekki"
    },
    "farm": {
        "Hausa": "Gona",
        "Igbo": "Ugbo",
        "Efik": "Ufọk utom",
        "Tiv": "Ityough",
        "Fulani": "Naatirde"
    },
    "teacher": {
        "Hausa": "Malami",
        "Igbo": "Onye nkuzi",
        "Efik": "Ekpep owo",
        "Tiv": "Or kpaa",
        "Fulani": "Jannginoowo"
    },
    "student": {
        "Hausa": "Ɗalibi",
        "Igbo": "Nwa akwụkwọ",
        "Efik": "Eyen ufok nwed",
        "Tiv": "Or kpaa kwagh",
        "Fulani": "Jannguɗo"
    },
    "chair": {
        "Hausa": "Kujera",
        "Igbo": "Oche",
        "Efik": "Akpakaha",
        "Tiv": "Ityough",
        "Fulani": "Jooɗorde"
    },
    "table": {
        "Hausa": "Tebur",
        "Igbo": "Tebụl",
        "Efik": "Okpokoro",
        "Tiv": "Ityough",
        "Fulani": "Taabal"
    },
    "road": {
        "Hausa": "Hanya",
        "Igbo": "Okporo ụzọ",
        "Efik": "Usung",
        "Tiv": "Ikyor",
        "Fulani": "Laawol"
    },
    "rain": {
        "Hausa": "Ruwan sama",
        "Igbo": "Mmiri ozuzo",
        "Efik": "Edim",
        "Tiv": "Ushigh",
        "Fulani": "Ndiyam"
    },
    "happiness": {
        "Hausa": "Farin ciki",
        "Igbo": "Ọṅụ",
        "Efik": "Idara esit",
        "Tiv": "Dooshima",
        "Fulani": "Weltaare"
    },
    "peace": {
        "Hausa": "Zaman lafiya",
        "Igbo": "Udo",
        "Efik": "Emem",
        "Tiv": "Mimi",
        "Fulani": "Jam"
    }
}

def show_header():
    print("\n" + "*" * 50)
    print("       NIGERIAN MULTILINGUAL DICTIONARY")
    print("*" * 50)
    print("English to Nigerian Indigenous Languages")
    print("Languages: Hausa | Igbo | Efik | Tiv | Fulani")
    print("*" * 50)







# ==========================================
# PERSON 3: LANGUAGE SELECTION MANAGER
# ==========================================

def show_languages():
    print("\nSUPPORTED LANGUAGES")

    languages = list(next(iter(dictionary.values())).keys())

    for index, language in enumerate(languages, 1):
        print(f"{index}. {language}")

    return languages


def choose_language():
    languages = list(next(iter(dictionary.values())).keys())

    while True:
        show_languages()
        selection = input("\nEnter language number: ").strip()

        if selection.isdigit():
            number = int(selection)

            if 1 <= number <= len(languages):
                return languages[number - 1]

        print("Invalid choice. Try again.")



