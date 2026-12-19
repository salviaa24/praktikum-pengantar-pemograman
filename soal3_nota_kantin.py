# 3. Nota Kantin Teknik UPB (Modul 1 & 2)

pembeli = input("Nama pembeli: ").strip().title()

menus = []
for i in range(1, 4):
    print(f"\n--- Menu ke-{i} ---")
    nama_menu = input("Nama menu   : ").strip().title()
    jumlah = int(input("Jumlah      : "))
    harga_satuan = float(input("Harga satuan: "))
    subtotal = jumlah * harga_satuan
    menus.append((nama_menu, jumlah, harga_satuan, subtotal))

total_sebelum_ppn = sum(item[3] for item in menus)
ppn = total_sebelum_ppn * 0.11
total_bayar = total_sebelum_ppn + ppn

lebar_total = 66
print("\n" + "=" * lebar_total)
print(f"{'NOTA KANTIN TEKNIK UPB':^{lebar_total}}")
print(f"Pembeli : {pembeli}")
print("=" * lebar_total)
print(f"{'Menu':<24} {'Qty':>5} {'Harga':>16} {'Subtotal':>18}")
print("-" * lebar_total)

for nama_menu, jumlah, harga_satuan, subtotal in menus:
    print(
        f"{nama_menu:<24} "
        f"{jumlah:>5,d} "
        f"{harga_satuan:>16,.0f} "
        f"{subtotal:>18,.0f}"
    )

print("-" * lebar_total)
print(f"{'Subtotal':<47} {total_sebelum_ppn:>18,.0f}")
print(f"{'PPN (11%)':<47} {ppn:>18,.0f}")
print(f"{'TOTAL BAYAR':<47} {total_bayar:>18,.0f}")
print("=" * lebar_total)
