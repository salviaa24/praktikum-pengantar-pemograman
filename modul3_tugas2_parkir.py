# 1.2 Tarif Parkir Progresif Kampus UPB

jenis = input("Jenis kendaraan (roda2/roda4): ").strip().lower()
durasi = int(input("Durasi parkir (jam): "))

if jenis == "roda2":
    tarif_dasar = 3000
    tarif_per_jam = 2000
    denda_menginap = 15000
elif jenis == "roda4":
    tarif_dasar = 5000
    tarif_per_jam = 4000
    denda_menginap = 30000
else:
    print("Jenis kendaraan tidak valid.")
    raise SystemExit

if durasi <= 0:
    total = 0
elif durasi <= 2:
    total = tarif_dasar
else:
    jam_tambahan = durasi - 2
    total = tarif_dasar + (jam_tambahan * tarif_per_jam)

if durasi > 10:
    total += denda_menginap

print(f"Total biaya parkir ({jenis}, {durasi} jam): Rp {total:,.0f}")
