# 1.3 Sistem Gaji Lembur Asisten Lab

jam_kerja = float(input("Masukkan total jam kerja minggu ini: "))
tarif_normal = float(input("Masukkan tarif per jam normal (Rp): "))

jam_normal_maks = 40

if jam_kerja > jam_normal_maks:
    jam_lembur = jam_kerja - jam_normal_maks
    gaji_pokok = jam_normal_maks * tarif_normal
    gaji_lembur = jam_lembur * (tarif_normal * 1.5)
    total_gaji = gaji_pokok + gaji_lembur
else:
    jam_lembur = 0
    gaji_pokok = jam_kerja * tarif_normal
    gaji_lembur = 0
    total_gaji = gaji_pokok

print(f"Jam lembur  : {jam_lembur:.1f} jam")
print(f"Gaji pokok  : Rp {gaji_pokok:,.0f}")
print(f"Gaji lembur : Rp {gaji_lembur:,.0f}")
print(f"Total gaji  : Rp {total_gaji:,.0f}")
