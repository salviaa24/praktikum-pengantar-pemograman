# 2.2 Statistik Variadik *args: mean, median, dan jangkauan (range)

def hitung_statistik(*angka: float) -> dict[str, float]:
    if not angka:
        raise ValueError("Minimal harus ada satu angka.")

    data_terurut = sorted(angka)
    n = len(data_terurut)

    mean_val = sum(data_terurut) / n

    tengah = n // 2
    if n % 2 == 1:
        median_val = float(data_terurut[tengah])
    else:
        median_val = (data_terurut[tengah - 1] + data_terurut[tengah]) / 2

    range_val = data_terurut[-1] - data_terurut[0]

    return {
        "mean": mean_val,
        "median": median_val,
        "range": range_val,
    }

if __name__ == "__main__":
    hasil = hitung_statistik(80, 95, 70, 88, 92, 75)
    print(f"Mean   : {hasil['mean']:.2f}")
    print(f"Median : {hasil['median']:.2f}")
    print(f"Range  : {hasil['range']:.2f}")
