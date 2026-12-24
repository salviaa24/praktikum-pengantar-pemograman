# 2.5 Sistem Rekapitulasi Presensi 14 Pertemuan

status_valid = {"H", "I", "S", "A"}
presensi = []

print("Masukkan status kehadiran (H=Hadir, I=Izin, S=Sakit, A=Alpha):")
for pertemuan in range(1, 15):
    while True:
        status = input(f"Pertemuan {pertemuan:02d}: ").strip().upper()
        if status in status_valid:
            presensi.append(status)
            break
        print("Status tidak valid. Gunakan H, I, S, atau A.")

print("\n=== REKAPITULASI PRESENSI ===")
for idx, status in enumerate(presensi, start=1):
    print(f"Pertemuan {idx:02d} : {status}")

hadir = presensi.count("H")
izin = presensi.count("I")
sakit = presensi.count("S")
alpha = presensi.count("A")
persentase_hadir = (hadir / len(presensi)) * 100

print("-" * 30)
print(f"Hadir     : {hadir}")
print(f"Izin      : {izin}")
print(f"Sakit     : {sakit}")
print(f"Alpha     : {alpha}")
print(f"Persentase: {persentase_hadir:.2f}%")
