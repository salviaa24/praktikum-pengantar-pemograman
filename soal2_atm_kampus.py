# 2. Pecahan Uang ATM Kampus (Modul 2)

nominal = int(input("Masukkan nominal penarikan (Rp): "))

lembar_100k = nominal // 100_000
sisa = nominal % 100_000

lembar_50k = sisa // 50_000
sisa = sisa % 50_000

lembar_20k = sisa // 20_000
sisa = sisa % 20_000

print("\n=== RINCIAN PECAHAN ATM KAMPUS ===")
print(f"Rp 100.000 : {lembar_100k} lembar")
print(f"Rp 50.000  : {lembar_50k} lembar")
print(f"Rp 20.000  : {lembar_20k} lembar")
print(f"Sisa uang tidak dapat dicairkan: Rp {sisa:,.0f}")
print(f"Apakah sisa sama dengan 0? {sisa == 0}")
