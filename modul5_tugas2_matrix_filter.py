# 1.2 Matrix Flattening dan Filtering dengan List Comprehension

matriks_2d = [
    [1, 2, 3, 4],
    [5, 6, 7, 8],
    [9, 10, 11, 12],
]

genap_flat = [angka for baris in matriks_2d for angka in baris if angka % 2 == 0]

print("Matriks 2D :", matriks_2d)
print("Genap 1D   :", genap_flat)
