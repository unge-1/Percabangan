print("Tarif berdasarkan jarak")
print("1. kurang dari/sama dengan 5km = Rp5.000/km")
print("2. 6 - 10 km = Rp4.000/km")
print("3. lebih dari 10km = Rp3000/km")
print("------------------------------------")

perjalanan = int(input("Masukkan jarak(km): "))

if perjalanan <= 5:
    harga = 5000
    bayar = perjalanan * harga
    print("total yang harus dibayar :Rp", bayar)
elif (perjalanan >= 6) and (perjalanan <= 10):
    harga = 4000
    bayar = perjalanan * harga
    print("total yang harus dibayar :Rp", bayar)
else:
    harga = 3000
    bayar = perjalanan * harga
    print("total yang harus dibayar :Rp", bayar)