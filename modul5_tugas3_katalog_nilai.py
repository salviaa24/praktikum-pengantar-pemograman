# 1.3 Katalog Nilai Berbasis Dictionary & Transkrip Berbobot

katalog_nilai = {
    "312610001": {
        "nama": "Salwa Salvia",
        "skor": {"tugas": 90, "uts": 85, "uas": 88},
    },
    "312610002": {
        "nama": "Raka Pratama",
        "skor": {"tugas": 80, "uts": 78, "uas": 82},
    },
    "312610003": {
        "nama": "Nadia Putri",
        "skor": {"tugas": 95, "uts": 92, "uas": 90},
    },
}

bobot = {"tugas": 0.30, "uts": 0.30, "uas": 0.40}

print(f"{'NIM':<12} {'Nama':<16} {'Tugas':>6} {'UTS':>6} {'UAS':>6} {'Nilai Akhir':>12}")
print("-" * 64)

for nim, data in katalog_nilai.items():
    skor = data["skor"]
    nilai_akhir = (
        skor["tugas"] * bobot["tugas"]
        + skor["uts"] * bobot["uts"]
        + skor["uas"] * bobot["uas"]
    )
    print(
        f"{nim:<12} {data['nama']:<16} "
        f"{skor['tugas']:>6.1f} {skor['uts']:>6.1f} {skor['uas']:>6.1f} "
        f"{nilai_akhir:>12.2f}"
    )
