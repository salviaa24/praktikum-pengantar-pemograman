# 1.5 Sistem Validasi Pajak Penghasilan PPh 21 (Tarif Progresif PKP Tahunan)

pkp = float(input("Masukkan PKP tahunan (Rp): "))

if pkp <= 0:
    pajak = 0.0
    lapisan = "0% (Tidak ada PKP)"
elif pkp <= 60_000_000:
    pajak = pkp * 0.05
    lapisan = "5%"
elif pkp <= 250_000_000:
    pajak = (60_000_000 * 0.05) + ((pkp - 60_000_000) * 0.15)
    lapisan = "15% (lapisan tertinggi)"
elif pkp <= 500_000_000:
    pajak = (
        (60_000_000 * 0.05)
        + (190_000_000 * 0.15)
        + ((pkp - 250_000_000) * 0.25)
    )
    lapisan = "25% (lapisan tertinggi)"
else:
    pajak = (
        (60_000_000 * 0.05)
        + (190_000_000 * 0.15)
        + (250_000_000 * 0.25)
        + ((pkp - 500_000_000) * 0.30)
    )
    lapisan = "30% (lapisan tertinggi)"

print(f"PKP Tahunan : Rp {pkp:,.0f}")
print(f"Tarif       : {lapisan}")
print(f"Estimasi PPh: Rp {pajak:,.0f}")
