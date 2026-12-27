# Modul 8: Aplikasi CRUD CLI Data Mahasiswa (Soal 2.1 - 2.5)

import csv
from pathlib import Path

PIN_ADMIN = "2026"
FILE_EKSPOR_CSV = Path("data_mahasiswa_export.csv")


def validasi_nim(nim: str) -> bool:
    """NIM harus berupa digit angka dengan panjang minimal 8 karakter."""
    nim_bersih = nim.strip()
    return nim_bersih.isdigit() and len(nim_bersih) >= 8


def tambah_mahasiswa(data: list[dict]) -> None:
    nim = input("Masukkan NIM (min. 8 digit angka): ").strip()
    if not validasi_nim(nim):
        print("[ERROR] NIM tidak valid. Harus angka minimal 8 digit.")
        return

    if any(mhs["nim"] == nim for mhs in data):
        print("[ERROR] NIM sudah terdaftar.")
        return

    nama = input("Masukkan Nama: ").strip().title()
    try:
        skor = float(input("Masukkan Skor (0-100): "))
        if not (0 <= skor <= 100):
            raise ValueError
    except ValueError:
        print("[ERROR] Skor harus berupa angka antara 0 sampai 100.")
        return

    data.append({"nim": nim, "nama": nama, "skor": skor})
    print("[OK] Data mahasiswa berhasil ditambahkan.")


def tampilkan_semua(data: list[dict]) -> None:
    if not data:
        print("[INFO] Belum ada data mahasiswa.")
        return

    print(f"\n{'NIM':<14} {'Nama':<24} {'Skor':>6}")
    print("-" * 48)
    for mhs in data:
        print(f"{mhs['nim']:<14} {mhs['nama']:<24} {mhs['skor']:>6.2f}")


def cari_rentang_skor(data: list[dict], batas_bawah: float, batas_atas: float) -> list[dict]:
    """2.2 Pencarian data berdasarkan rentang skor inklusif."""
    if batas_bawah > batas_atas:
        batas_bawah, batas_atas = batas_atas, batas_bawah
    return [mhs for mhs in data if batas_bawah <= mhs["skor"] <= batas_atas]


def reset_total_data(data: list[dict]) -> None:
    """2.5 Reset total data di memori dengan verifikasi PIN admin."""
    pin = input("Masukkan PIN admin untuk reset total: ").strip()
    if pin != PIN_ADMIN:
        print("[ERROR] PIN admin salah. Reset dibatalkan.")
        return

    yakin = input("Yakin ingin menghapus SEMUA data di memori? (y/n): ").strip().lower()
    if yakin == "y":
        data.clear()
        print("[OK] Seluruh data mahasiswa di memori telah dihapus.")
    else:
        print("[INFO] Reset dibatalkan.")


def ekspor_ke_csv(data: list[dict], filepath: Path = FILE_EKSPOR_CSV) -> None:
    """2.3 Ekspor otomatis seluruh isi List of Dictionaries ke file CSV."""
    filepath.parent.mkdir(parents=True, exist_ok=True)
    fieldnames = ["nim", "nama", "skor"]

    with filepath.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(data)

    print(f"[OK] Ekspor otomatis selesai ke '{filepath}' ({len(data)} baris).")


def konfirmasi_keluar() -> bool:
    """2.1 Konfirmasi sebelum keluar dari aplikasi."""
    jawab = input("Apakah Anda yakin ingin keluar? (y/n): ").strip().lower()
    return jawab == "y"


def jalankan_cli() -> None:
    data_mahasiswa: list[dict] = [
        {"nim": "312610001", "nama": "Salwa Salvia", "skor": 88.0},
        {"nim": "312610002", "nama": "Raka Pratama", "skor": 79.5},
    ]

    while True:
        print("\n=== CRUD CLI DATA MAHASISWA UPB ===")
        print("1. Tambah Mahasiswa")
        print("2. Tampilkan Semua Data")
        print("3. Cari Berdasarkan Rentang Skor")
        print("4. Reset Total Data (PIN Admin)")
        print("5. Keluar & Ekspor CSV")

        pilihan = input("Pilih menu (1-5): ").strip()

        if pilihan == "1":
            tambah_mahasiswa(data_mahasiswa)
        elif pilihan == "2":
            tampilkan_semua(data_mahasiswa)
        elif pilihan == "3":
            try:
                min_s = float(input("Skor minimum: "))
                max_s = float(input("Skor maksimum: "))
                hasil = cari_rentang_skor(data_mahasiswa, min_s, max_s)
                print(f"Ditemukan {len(hasil)} mahasiswa:")
                tampilkan_semua(hasil)
            except ValueError:
                print("[ERROR] Rentang skor harus berupa angka.")
        elif pilihan == "4":
            reset_total_data(data_mahasiswa)
        elif pilihan == "5":
            if konfirmasi_keluar():
                ekspor_ke_csv(data_mahasiswa)
                print("Program selesai.")
                break
        else:
            print("[WARN] Pilihan tidak valid.")


if __name__ == "__main__":
    jalankan_cli()
