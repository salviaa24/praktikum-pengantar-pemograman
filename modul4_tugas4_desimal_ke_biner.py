# 2.4 Konversi Bilangan Desimal ke Biner

desimal = int(input("Masukkan bilangan bulat desimal: "))

if desimal == 0:
    biner = "0"
else:
    negatif = desimal < 0
    n = abs(desimal)
    sisa_list = []

    while n > 0:
        sisa = n % 2
        sisa_list.append(str(sisa))
        n //= 2

    biner = "".join(reversed(sisa_list))
    if negatif:
        biner = "-" + biner

print(f"Biner: {biner}")
