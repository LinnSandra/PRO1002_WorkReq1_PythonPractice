print("\n**************************************")
input("Velkommen! Trykk Enter for å begynne")
print("**************************************\n")

# ==============================
# Oppgave 3: Sum av tre tall 
# ==============================
print("------------------") 
print("SUM AV TRE TALL ➕")
print("------------------")
print()

numbers = []

print("Skriv inn tre tall.")
print()

for i in range(3):
    num = int(input(f"Tall {i + 1}: "))  
    numbers.append(num)                  

total = sum(numbers) 

print()
print("Tallene du skrev inn:", numbers)
print("Summen er:", total)

if total % 2 == 0:
    print("Summen er ett partall ✨")
else:
    print("Summen er ett oddetall 🌸")
print("\n***********************************************")
input("Trykk Enter for å gå videre til neste oppgave")
print("***********************************************\n")

# ==============================
# Oppgave 4: FRUKTKURV
# ==============================
print("---------") 
print("FRUKTKURV")
print("---------")
print()

fruits = {
    "kirsebær": 10,
    "jordbær": 5,
    "blåbær": 8
}

print("Vi har disse fruktene tilgjengelig:")
for fruit in fruits:
    print("-", fruit)

print()
choice = input("Hvilken frukt vil du sjekke? 🍓🍒🫐 ").strip().lower()

if choice in fruits:
    print(f"\nVi har {fruits[choice]} stk {choice}. ✨")
    print("Bokstaver i fruktnavnet:")

    for letter in choice:
        print(letter)
else:
    print("\nVi har dessverre ikke den frukten 😢")
print("\n***********************************************")
input("Trykk Enter for å gå videre til neste oppgave")
print("***********************************************\n")

# ==============================
# Oppgave 5: TEMPERATURKONVERTERING
# ==============================
print("--------------------------") 
print("TEMPERATURKONVERTERING 🌡️")
print("--------------------------")
print()

print("Skriv inn temperatur i Celsius, så konverterer jeg den til Fahrenheit for deg!")
print()

celsius = float(input("Temperatur i Celsius: "))
fahrenheit = (celsius * 9/5) + 32

temp_list = [celsius, fahrenheit]
print("Temperaturliste:", temp_list)

temps = f"{celsius}°C tilsvarer {fahrenheit}°F"

print()
print(temps)
if fahrenheit > 80:
    print("Det er varmt ! 🔥")
else:
    print("Det er ikke så varmt ❄️")
print("\n***********************************************")
input("Trykk Enter for å gå videre til neste oppgave")
print("***********************************************\n")

# ==============================
# Oppgave 9: GJETTELEK
# ==============================
print("--------------------------") 
print("VELKOMMEN TIL GJETTELEK 🎉")
print("--------------------------") 
print()
secret_number = 7 #(shhh 🤫)
guesses = []

while True:
    guess = int(input("Gjett mitt hemmelige tall (mellom 1 og 10) 💭: "))
    guesses.append(guess)
    if guess == secret_number:
        print("\nWOHOO !! Du greide det ✨")
        break
    else:
        print("\nFeeeeil. Prøv igjen 🤍")
print("\nDu gjettet:", guesses)
print("\n***********************************************")
input("Trykk Enter for å gå videre til neste oppgave")
print("***********************************************\n")

# ==============================
# Oppgave 10: HANDLELISTE 🛒
# ==============================
print("--------------")
print("HANDLELISTE 🛒")
print("--------------")
print("\nLegg til varer i handlelisten din.")
print("Skriv 'ferdig' for å avslutte.")
print()

shopping_list = [] 

while True:
    item = input(" 🛒 ")

    if item.lower() == "ferdig":
        break 
    shopping_list.append(item)


print("\nDette er handlelisten din:", shopping_list)

if len(shopping_list) > 3:
    print("\ner kjøleskapet tomt ? 👀")
else:
    print("\ndet var ikke mye du trengte 😊🤍")
print("\n******************************************************************")
input("Bra jobba! Alle oppgavene er fullført.Trykk Enter for å avslutte")
print("******************************************************************\n")