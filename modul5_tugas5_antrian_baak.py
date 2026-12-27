# 1.5 Sistem Antrian Loket Pengambilan Ijazah (FIFO: append & pop(0))

antrian_baak = []

def tambah_antrian(nama_mahasiswa: str) -> None:
    antrian_baak.append(nama_mahasiswa.strip())
    print(f"[MASUK] {nama_mahasiswa} masuk antrian. Total: {len(antrian_baak)}")

def layani_antrian() -> None:
    if not antrian_baak:
        print("[INFO] Antrian kosong, tidak ada mahasiswa yang dilayani.")
        return
    dilayani = antrian_baak.pop(0)
    print(f"[LAYANI] {dilayani} sedang mengambil ijazah. Sisa antrian: {len(antrian_baak)}")

tambah_antrian("Andi")
tambah_antrian("Siti")
tambah_antrian("Bima")
layani_antrian()
layani_antrian()
print("Sisa antrian saat ini:", antrian_baak)
