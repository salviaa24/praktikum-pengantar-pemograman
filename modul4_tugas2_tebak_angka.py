# 2.2 Game Tebak Angka (1-100, maksimal 5 kesempatan)

import random

rahasia = random.randint(1, 100)
maks_kesempatan = 5
percobaan = 0
menang = False

print("Tebak angka rahasia antara 1 sampai 100 (maksimal 5 kali).")

while percobaan < maks_kesempatan:
    tebakan = int(input(f"Percobaan {percobaan + 1}/{maks_kesempatan} - Tebakanmu: "))
    percobaan += 1

    if tebakan == rahasia:
        menang = True
        break
    elif tebakan > rahasia:
        print("Terlalu Besar")
    else:
        print("Terlalu Kecil")

if menang:
    print(f"Selamat! Kamu menebak angka {rahasia} dalam {percobaan} percobaan.")
else:
    print(f"Kesempatan habis. Angka rahasianya adalah {rahasia}.")
