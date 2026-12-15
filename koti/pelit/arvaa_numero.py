import random

print("1. (1-10) 2. (1-100) 3. (1-1000)")
taso = input("Valitse vaikeustaso:")

luku = input(f"Valitse luku väliltä {taso}")

while True:
    if taso == 1:
        kone = random.randint(1, 10)

        if kone == luku:
            print(f"Voitit! Luku oli {kone}")
            break
        else:
            print("Väärin!")

    elif taso == 2:
        kone2 = random.randint(1, 100)

        if kone2 == luku:
            print(f"Voitit! Luku oli {kone2}")
            break
        else:
            print("Väärin!")

    elif taso == 3:
        kone3 = random.randint(1, 1000)

        if kone3 == luku:
            print(f"Oikein! Luku oli {kone3}")
        else:
            print("Väärin!")
    else:
        print("Tuntematon komento!")