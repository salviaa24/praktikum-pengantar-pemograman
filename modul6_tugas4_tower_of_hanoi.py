# 2.4 Tower of Hanoi Rekursif

def tower_of_hanoi(n: int, asal: str, bantu: str, tujuan: str) -> None:
    if n <= 0:
        return
    if n == 1:
        print(f"Pindahkan piringan 1 dari {asal} ke {tujuan}")
        return

    tower_of_hanoi(n - 1, asal, tujuan, bantu)
    print(f"Pindahkan piringan {n} dari {asal} ke {tujuan}")
    tower_of_hanoi(n - 1, bantu, asal, tujuan)

if __name__ == "__main__":
    jumlah_piringan = int(input("Masukkan jumlah piringan (N): "))
    print(f"\nLangkah pemindahan {jumlah_piringan} piringan (A -> C):")
    tower_of_hanoi(jumlah_piringan, "A", "B", "C")
    print(f"Total langkah minimum: {(2 ** jumlah_piringan) - 1}")
