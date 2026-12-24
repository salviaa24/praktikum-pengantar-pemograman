# 1.4 Routing Menu CLI dengan Match-Case (Python 3.10+)

print("=== MENU ADMINISTRASI SERVER ===")
print("1. Cek Penggunaan Memori")
print("2. Cek Penyimpanan Disk")
print("3. Restart Apache")

pilihan = input("Pilih menu (1-3): ").strip()

match pilihan:
    case "1":
        print("[INFO] Menjalankan pengecekan penggunaan memori (free -h)...")
    case "2":
        print("[INFO] Menjalankan pengecekan penyimpanan disk (df -h)...")
    case "3":
        print("[INFO] Mengirim perintah restart layanan Apache...")
    case _:
        print("[WARN] Pilihan tidak dikenal. Kembali ke prompt utama.")
