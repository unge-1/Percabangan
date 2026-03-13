belanja = (input("Masukan harga belanjaan :"))

harga = int(belanja)
diskon = 0

if harga >= 500000:
    diskon = 20/100
    print("Selamat kamu mendapat Diskon 20%")
elif harga >= 250000 :
    diskon = 10/100
    print("Selamat kamu mendapat Diskon 10%")
else:
    print("Maaf, kamu tidak mendapat diskon")

total_bayar = harga - (harga * diskon)
print("Total yang harus dibayar adalah: ", total_bayar)
