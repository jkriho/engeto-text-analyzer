from sys import exit
from collections import defaultdict

TEXTS = [
    """Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.""",
    """At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.""",
    """The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossils in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.""",
]

# počet textu k analyze
text_count = len(TEXTS)

# seznam registrovanych uzivatelu s pristupem
users = {
    "user": ["bob", "ann", "mike", "liz"],
    "password": ["123", "pass123", "password123", "pass123"],
}

# zadani uzivatelskeho jmena a hesla
user = input("Zadej uživatelské jméno :")
password = input(f"{user}, zadej heslo :")

# kontrola jmena a hesla
user_check = next((i for i, v in enumerate(users["user"]) if v == user), None)
password_check = next(
    (i for i, v in enumerate(users["password"]) if v == password), None
)

# uživatel není registrován - ukonči program
if (user_check is None or password_check is None) or (user_check != password_check):
    print("-" * 45)
    print(f"  username : {user}")
    print(f"  password : {password}")
    print("-" * 45)
    print("  unregistered user, terminating the program.")
    exit()

# registrovany uzivatel - welcome
print("-" * 45)
print(f"  username : {user}")
print(f"  password : {password}")
print("-" * 45)
print(f"  Welcome to the app, {user}")
print(f"  We have {text_count} texts to be analyzed")
print("-" * 45)
print("")

# Zjistit cislo textu který bude analyzován
txt_number = ""
while True:
    txt_number = input(f"  Enter a number btw. 1 and {text_count} to select: ")
    if txt_number == "Q":
        exit()
    if txt_number.isdigit():
        txt_number = int(txt_number)
        if txt_number > 0 and txt_number <= text_count:
            break
        else:
            print(f"Číslo textu musí být v rozmezí [1 - {text_count}]")
            continue
    print("Nezadal jsi validní číslo. ")

# Vybraný text rozparsovat na jednotliva slova a spočítat celkový počet slov
words = TEXTS[txt_number - 1].split()
words = [w.replace(".", "") for w in words]
words = [w.replace(",", "") for w in words]
word_total = len(words)

# Celkem slov začínajících velkým písmenem
word_start_upper = len([w for w in words if w[0].isupper() and not w.isupper()])
# Celkem slov psanych  velkým písmem
word_total_upper = len([w for w in words if w.isupper()])
# Celkem slov psanych  malým písmem
word_total_lower = len([w for w in words if w.islower()])
# Celkem čísel
word_digit = len([w for w in words if w[0].isdigit()])
# suma čísel
word_suma = sum([int(x) for x in words if x.isdigit()])

# zjisti unikátní délku slov a jejich počet
word_length = [len(w) for w in words]
word_result = defaultdict(int, {x: word_length.count(x) for x in set(word_length)})

# Vytiskni výslednou statistiku
print("-" * 45)
print(f"  There are {word_total} words in the selected text")
print(f"  There are {word_start_upper} titlecase words")
print(f"  There are {word_total_upper} uppercase words")
print(f"  There are {word_total_lower} lowercase words")
print(f"  There are {word_digit} numeric strings")
print(f"  The sum of all the numbers  {word_suma}")
print("-" * 45)
print("| LEN | OCCURENCES                    | NR. |")
print("-" * 45)

for word_len, word_cnt in word_result.items():
    print(
        f"|  {word_len:>2} | "
        + "*" * word_cnt
        + " " * (30 - word_cnt)
        + "| "
        + f"{word_cnt:>3}"
        + " |"
    )
print("-" * 45)
