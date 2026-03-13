Nilai = int(input("Masukan Nilai :"))
Penghasilan = int(input("Masukan Penghasilan Orang Tua :"))

if Nilai >= 90 and Penghasilan < 5000000:
    print("Selamat Anda Mendapat Beasiswa 100%")
elif Nilai >= 85 and Penghasilan < 8000000:
    print("Selamat Anda Mendapat Beasiswa 50%")
else:
    print("Maaf Anda Tidak Mendapat Beasiswa")
