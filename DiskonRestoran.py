usia = int (input("Masukkan usia Anda: "))  
harga_makanan = 100000           
if usia > 0 and usia <= 12:
    diskon = 50/100
    print("Anak - anak dapat diskon 50% LUMAYAN")
elif usia > 12 and usia <= 17:
    diskon = 0
    print("Ga dapet diskon kamu masih mampu bayar")
elif usia > 17 and usia <= 60:
    diskon = 0
    print("Ga dapet diskon kamu masih mampu bayar")
else:
    diskon = 30/100
    print("Lansia dapat diskon 30% LUMAYAN")

total_bayar = harga_makanan - (harga_makanan * diskon)
print("Total yang harus dibayar adalah: ", total_bayar) 