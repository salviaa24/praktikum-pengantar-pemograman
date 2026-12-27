# 1.2 Kalkulator Akar Kuadrat Defensif

import math


def hitung_akar_kuadrat(nilai: float) -> float:
    if nilai < 0:
        raise ValueError("Tidak dapat menghitung akar kuadrat dari bilangan negatif.")
    return math.sqrt(nilai)


if __name__ == "__main__":
    try:
        angka = float(input("Masukkan angka: "))
        hasil = hitung_akar_kuadrat(angka)
        print(f"Akar kuadrat dari {angka} adalah {hasil:.4f}")
    except ValueError as err:
        print(f"[ERROR] {err}")
