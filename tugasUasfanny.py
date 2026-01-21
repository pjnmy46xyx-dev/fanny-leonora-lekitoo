import random

print("=== GAME TEBAK ANGKA ===")

main_lagi = "y"

while main_lagi.lower() == "y":
    level = 1
    max_level = 3

    while level <= max_level:
        if level == 1:
            batas = 10
        elif level == 2:
            batas = 50
        else:
            batas = 100

        angka_rahasia = random.randint(1, batas)
        print(f"\nLevel {level}")
        print(f"Tebak angka antara 1 sampai {batas}")

        while True:
            tebakan = int(input("Masukkan nilai: "))

            if tebakan < angka_rahasia:
                print("Bilangan lebih kecil")
            elif tebakan > angka_rahasia:
                print("Bilangan lebih besar")
            else:
                print("🎉 Anda benar!")
                break

        level += 1

    main_lagi = input("\nAnda ingin mengulang? (y/t): ")

print("Terima kasih sudah bermain 🙏")