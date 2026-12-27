# 1.3 Pencarian Kata Kunci pada Berkas Teks (auto-buat naskah.txt jika belum ada)

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SAMPLES_DIR = BASE_DIR / "samples"
DEFAULT_NASKAH = SAMPLES_DIR / "naskah.txt"


def siapkan_naskah_default(filepath: Path) -> None:
    if not filepath.exists():
        filepath.parent.mkdir(parents=True, exist_ok=True)
        filepath.write_text(
            "Praktikum Pengantar Pemrograman di Universitas Pelita Bangsa.\n"
            "Mahasiswa belajar Python dasar, file I/O, dan penanganan error.\n"
            "Pencarian kata kunci dilakukan per baris dengan enumerate().\n",
            encoding="utf-8",
        )


def cari_kata_kunci(filepath: Path, kata_kunci: str) -> list[tuple[int, str]]:
    siapkan_naskah_default(filepath)
    target = kata_kunci.strip().lower()
    hasil = []

    with filepath.open("r", encoding="utf-8") as file:
        for nomor_baris, isi_baris in enumerate(file, start=1):
            teks = isi_baris.rstrip("\r\n")
            if target in teks.lower():
                hasil.append((nomor_baris, teks))
    return hasil


if __name__ == "__main__":
    kata = input("Masukkan kata kunci yang dicari: ").strip()
    if not kata:
        print("[WARN] Kata kunci tidak boleh kosong.")
    else:
        temuan = cari_kata_kunci(DEFAULT_NASKAH, kata)
        if not temuan:
            print(f"Kata kunci '{kata}' tidak ditemukan pada {DEFAULT_NASKAH.name}.")
        else:
            print(f"Ditemukan pada {len(temuan)} baris ({DEFAULT_NASKAH.name}):")
            for baris, teks in temuan:
                print(f"  Baris {baris}: {teks}")
