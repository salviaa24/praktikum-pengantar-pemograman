# 2.3 Penyortir Katalog Produk via Lambda Dinamis

from typing import Literal

produk_katalog = [
    {"nama": "Mechanical Keyboard", "harga": 450000, "stok": 12},
    {"nama": "Mouse Wireless", "harga": 150000, "stok": 30},
    {"nama": "Monitor 24 Inch", "harga": 1650000, "stok": 5},
    {"nama": "USB Hub", "harga": 95000, "stok": 20},
]

def sortir_produk(
    katalog: list[dict],
    berdasarkan: Literal["harga", "stok"] = "harga",
    descending: bool = False,
) -> list[dict]:
    if berdasarkan not in ("harga", "stok"):
        raise ValueError("Kunci sortir harus 'harga' atau 'stok'.")
    return sorted(katalog, key=lambda item: item[berdasarkan], reverse=descending)

print("Urut berdasarkan harga (termurah):")
for item in sortir_produk(produk_katalog, "harga"):
    print(f"  - {item['nama']}: Rp {item['harga']:,} (stok {item['stok']})")

print("\nUrut berdasarkan stok (terbanyak):")
for item in sortir_produk(produk_katalog, "stok", descending=True):
    print(f"  - {item['nama']}: stok {item['stok']} (Rp {item['harga']:,})")
