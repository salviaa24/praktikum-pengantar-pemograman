# 1. Kartu Data Praktikan (Modul 1 & 2)

nama_raw = input("Masukkan nama lengkap : ")
nim_raw = input("Masukkan NIM          : ")
umur_raw = input("Masukkan umur         : ")
ipk_raw = input("Masukkan IPK          : ")
status_raw = input("Status aktif (Y/T)    : ")

# Pembersihan & konversi tipe data
nama = nama_raw.strip().title()
nim = str(nim_raw.strip())
umur = int(umur_raw.strip())
ipk = float(ipk_raw.strip())
status_aktif = status_raw.strip().upper() == "Y"

# Format nilai untuk tampilan tabel
baris_data = [
    ("Nama Lengkap", nama, type(nama).__name__),
    ("NIM", nim, type(nim).__name__),
    ("Umur", str(umur), type(umur).__name__),
    ("IPK", f"{ipk:.2f}", type(ipk).__name__),
    ("Status Aktif", str(status_aktif), type(status_aktif).__name__),
]

print("\n" + "=" * 54)
print(f"{'KARTU DATA PRAKTIKAN':^54}")
print("=" * 54)
print(f"{'Variabel':<16} | {'Nilai':<20} | {'Tipe':<12}")
print("-" * 54)
for label, nilai, tipe in baris_data:
    print(f"{label:<16} | {nilai:<20} | {tipe:<12}")
print("=" * 54)
