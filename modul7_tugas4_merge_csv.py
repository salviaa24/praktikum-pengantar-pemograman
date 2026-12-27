# 1.4 Backup dan Merge Dua File CSV (auto-buat sample CSV jika belum ada)

import csv
import shutil
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
SAMPLES_DIR = BASE_DIR / "samples"
FILE_A = SAMPLES_DIR / "nilai_kelas_a.csv"
FILE_B = SAMPLES_DIR / "nilai_kelas_b.csv"
OUTPUT_CSV = BASE_DIR / "master_nilai_praktikan.csv"
BACKUP_DIR = BASE_DIR / "backup_csv"


def siapkan_sample_csv() -> None:
    SAMPLES_DIR.mkdir(parents=True, exist_ok=True)
    if not FILE_A.exists():
        FILE_A.write_text(
            "nim,nama,kelas,nilai\n"
            "312610001,Salwa Salvia,TIF.26.A1,90\n"
            "312610002,Raka Pratama,TIF.26.A1,82\n",
            encoding="utf-8",
        )
    if not FILE_B.exists():
        FILE_B.write_text(
            "nim,nama,kelas,nilai\n"
            "312610003,Nadia Putri,TIF.26.A2,88\n"
            "312610004,Dimas Saputra,TIF.26.A2,79\n",
            encoding="utf-8",
        )


def backup_file(file_path: Path, backup_dir: Path) -> Path:
    backup_dir.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    target = backup_dir / f"{file_path.stem}_{stamp}{file_path.suffix}"
    shutil.copy2(file_path, target)
    return target


def merge_csv_nilai(
    file_a: Path = FILE_A,
    file_b: Path = FILE_B,
    output_file: Path = OUTPUT_CSV,
    backup_dir: Path = BACKUP_DIR,
) -> None:
    siapkan_sample_csv()

    backup_a = backup_file(file_a, backup_dir)
    backup_b = backup_file(file_b, backup_dir)

    rows_merged = []
    fieldnames = None

    for source in (file_a, file_b):
        with source.open("r", encoding="utf-8", newline="") as f:
            reader = csv.DictReader(f)
            if not reader.fieldnames:
                raise ValueError(f"Header CSV kosong pada {source.name}")
            if fieldnames is None:
                fieldnames = list(reader.fieldnames)
            for row in reader:
                rows_merged.append({col: row.get(col, "") for col in fieldnames})

    output_file.parent.mkdir(parents=True, exist_ok=True)
    with output_file.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows_merged)

    print(f"Backup selesai : {backup_a.name}, {backup_b.name}")
    print(f"Master CSV     : {output_file.name} ({len(rows_merged)} baris data)")


if __name__ == "__main__":
    merge_csv_nilai()
