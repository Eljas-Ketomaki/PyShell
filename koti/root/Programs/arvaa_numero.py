import random

print("1. (1-10) 2. (1-100) 3. (1-1000)")
taso = input("Valitse vaikeustaso: ")

if taso == "1":
    kone = random.randint(1, 10)
elif taso == "2":
    kone = random.randint(1, 100)
elif taso == "3":
    kone = random.randint(1, 1000)
else:
    print("Tuntematon komento!")
    exit()

while True:
    try:
        luku = int(input("Valitse luku: "))
    except ValueError:
        print("Anna kokonaisluku!")
        continue

    if luku == kone:
        print(f"Voitit! Luku oli {kone}")
        valinta = input("Haluatko pelata uudestaan? (k/e): ")
        if valinta == "k":
            continue
        else:
            break

    elif luku < kone:
        print("Väärin! Luku on suurempi.")
    else:
        print("Väärin! Luku on pienempi.")
