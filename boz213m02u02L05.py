
# m02u02L05

date = input("Dogum tarihinizi girin (8 basamakli): ")

if len(date) != 8 or not date.isdecimal():
    print("Gecersiz tarih girdiniz!")
else:
    # Birden fazla rakam oldugu surece tekrarla
    while len(date) > 1:
        total = 0

        # Tum rakamlari topla
        for digit in date:
            total += int(digit)

        # Sonucu string olarak sakla
        date = str(total)

    print("Yasam Rakaminiz: " + date)
