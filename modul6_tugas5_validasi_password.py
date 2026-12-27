# 2.5 Sistem Validasi Kredensial Pengguna (Password Validator Modular)

def cek_panjang_valid(password: str, min_panjang: int = 8) -> bool:
    return len(password) >= min_panjang

def ada_huruf_besar(password: str) -> bool:
    return any(ch.isupper() for ch in password)

def ada_angka(password: str) -> bool:
    return any(ch.isdigit() for ch in password)

def ada_karakter_khusus(password: str) -> bool:
    return any(not ch.isalnum() for ch in password)

def validasi_password(password: str) -> tuple[bool, list[str]]:
    masalah = []
    if not cek_panjang_valid(password):
        masalah.append("Minimal 8 karakter.")
    if not ada_huruf_besar(password):
        masalah.append("Harus mengandung minimal 1 huruf besar (A-Z).")
    if not ada_angka(password):
        masalah.append("Harus mengandung minimal 1 angka (0-9).")
    if not ada_karakter_khusus(password):
        masalah.append("Harus mengandung minimal 1 karakter khusus (misal: !@#$%).")
    return (len(masalah) == 0, masalah)

if __name__ == "__main__":
    sandi = input("Masukkan password: ")
    valid, pesan = validasi_password(sandi)
    if valid:
        print("Password VALID dan memenuhi semua kriteria.")
    else:
        print("Password TIDAK VALID:")
        for item in pesan:
            print(f"  - {item}")
