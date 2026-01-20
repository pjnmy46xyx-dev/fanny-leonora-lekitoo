import random

ulang = "Y"

while ulang == "Y":
    bilangan = random.randint(1, 100)

    print("Masukkan nilai (1 - 100)")

    while True:
        nilai = int(input("Masukkan nilai : "))

        if nilai > bilangan:
            print("Bilangan lebih besar")
        elif nilai < bilangan:
            print("Bilangan lebih kecil")
        else:
            print("Anda benar")
            print("Bilangan :", bilangan)
            break

    ulang = input("Anda ingin mengulang? (Y/T) : ").upper()

print("Program selesai")