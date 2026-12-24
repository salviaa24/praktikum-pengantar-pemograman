# 1.1 Kalkulator Indeks Massa Tubuh (BMI)

berat = float(input("Masukkan berat badan (kg): "))
tinggi = float(input("Masukkan tinggi badan (m): "))

if berat <= 0 or tinggi <= 0:
    print("Berat dan tinggi badan harus lebih dari 0.")
else:
    bmi = berat / (tinggi ** 2)

    if bmi < 18.5:
        status = "Kurang"
    elif bmi < 25.0:
        status = "Normal"
    elif bmi < 30.0:
        status = "Kelebihan Berat"
    elif bmi < 35.0:
        status = "Obesitas I"
    else:
        status = "Obesitas Ekstrem"

    print(f"BMI    : {bmi:.2f}")
    print(f"Status : {status}")
