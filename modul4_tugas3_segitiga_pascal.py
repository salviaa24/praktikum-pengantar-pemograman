# 2.3 Pola Segitiga Pascal Berbasis Nested Loop

tinggi = int(input("Masukkan jumlah baris (N): "))

for baris in range(tinggi):
    print(" " * (tinggi - baris - 1), end="")
    nilai = 1
    for kolom in range(baris + 1):
        print(f"{nilai} ", end="")
        nilai = nilai * (baris - kolom) // (kolom + 1)
    print()
