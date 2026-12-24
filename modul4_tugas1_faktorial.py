# 2.1 Kalkulator Faktorial dan Kombinasi (nCr) dengan while loop

def faktorial_while(k: int) -> int:
    hasil = 1
    i = 2
    while i <= k:
        hasil *= i
        i += 1
    return hasil

n = int(input("Masukkan nilai n: "))
r = int(input("Masukkan nilai r: "))

if n < 0 or r < 0 or r > n:
    print("Input tidak valid. Pastikan 0 <= r <= n.")
else:
    n_fakt = faktorial_while(n)
    r_fakt = faktorial_while(r)
    nr_fakt = faktorial_while(n - r)
    kombinasi = n_fakt // (r_fakt * nr_fakt)

    print(f"{n}! = {n_fakt}")
    print(f"C({n}, {r}) = {kombinasi}")
