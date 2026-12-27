# 1.1 Sanitasi dan Ekstraksi Email Mahasiswa

DOMAIN_KAMPUS = "mhs.pelitabangsa.ac.id"


def ekstrak_email_kampus(email_raw: str) -> tuple[str, str]:
    email = email_raw.strip().lower()
    if not email.endswith(f"@{DOMAIN_KAMPUS}"):
        raise ValueError(f"Email harus menggunakan domain @{DOMAIN_KAMPUS}")

    bagian = email.split("@")
    if len(bagian) != 2 or not bagian[0]:
        raise ValueError("Format email tidak valid.")

    username, domain = bagian
    return username, domain


if __name__ == "__main__":
    email_input = input("Masukkan email kampus: ")
    try:
        username, domain = ekstrak_email_kampus(email_input)
        print(f"Username : {username}")
        print(f"Domain   : {domain}")
    except ValueError as err:
        print(f"[ERROR] {err}")
