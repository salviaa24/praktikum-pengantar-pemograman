# 1.1 Deduplikasi Peserta Seminar (List -> Set -> Sorted List)

email_peserta = [
    "budi@upb.ac.id",
    "ani@upb.ac.id",
    "Budi@upb.ac.id",
    "citra@upb.ac.id",
    "ani@upb.ac.id",
    "doni@upb.ac.id",
]

# Normalisasi huruf kecil lalu konversi ke Set untuk deduplikasi
email_unik_set = {email.strip().lower() for email in email_peserta}
email_terurut = sorted(email_unik_set)

print("Jumlah data awal :", len(email_peserta))
print("Jumlah email unik:", len(email_terurut))
print("Daftar email terurut:")
for idx, email in enumerate(email_terurut, start=1):
    print(f"  {idx}. {email}")
