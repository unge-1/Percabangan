mobil = 5000 
motor = 2000
tambahan_biaya_parkir = 10000

print("Mobil: ",mobil)
print("Motor :",motor)
print("Denda Lebih dari 5 jam : ",tambahan_biaya_parkir)
print("----------------------------------------------")


kendaraan = input("Masukan Jenis Kendaraan (mobil/motor) :").lower().strip()
#.lower() → agar huruf besar/kecil tidak masalah
#.strip() → agar spasi tidak mengganggu
durasi = int(input("Masukan Durasi Parkir (jam) :"))

if kendaraan == "mobil":
    biaya = mobil * durasi
elif kendaraan == "motor":
    biaya = motor * durasi
else: 
    print("Jenis kendaraan tidak valid. Harap masukkan 'mobil' atau 'motor'.")
    biaya = 0

# cek denda parkir
if durasi > 5:
    biaya = biaya + tambahan_biaya_parkir
    print("Biaya tambahan parkir sebesar : ", tambahan_biaya_parkir)    
elif durasi <= 5:
    print("Tidak ada biaya tambahan parkir karena durasi parkir tidak melebihi 5 jam")

total_bayar = biaya 
print("Total yang harus dibayar: ", total_bayar)