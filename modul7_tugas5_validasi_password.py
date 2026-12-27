# 1.5 Validator Kata Sandi Akun Lab


def periksa_kekuatan_password(password: str, min_panjang: int = 8) -> tuple[bool, list[str]]:
    pelanggaran = []

    if len(password) < min_panjang:
        pelanggaran.append(f"Minimal {min_panjang} karakter.")
    if not any(ch.isupper() for ch in password):
        pelanggaran.append("Harus ada minimal 1 huruf besar (A-Z).")
    if not any(ch.islower() for ch in password):
        pelanggaran.append("Harus ada minimal 1 huruf kecil (a-z).")
    if not any(ch.isdigit() for ch in password):
        pelanggaran.append("Harus ada minimal 1 digit angka (0-9).")
    if not any(not ch.isalnum() for ch in password):
        pelanggaran.append("Harus ada minimal 1 karakter simbolik (misal: !@#$%).")

    return (len(pelanggaran) == 0, pelanggaran)


if __name__ == "__main__":
    sandi = input("Masukkan password akun lab: ")
    valid, catatan = periksa_kekuatan_password(sandi)
    if valid:
        print("Password KUAT dan valid.")
    else:
        print("Password BELUM memenuhi syarat:")
        for item in catatan:
            print(f"  - {item}")
