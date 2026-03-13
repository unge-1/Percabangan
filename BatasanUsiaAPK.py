Film = str(input("Masukan Nama Film :"))
kategori = str(input("Masukan Kategori filem (Semua/Remaja/Dewasa):"))
Usia = int(input("Masukan Usia : "))

if kategori == "semua":
    print ("Kamu Boleh Menonton")

elif kategori == "Remaja":
    if Usia >= 13:
        print("Kamu Diizinkan Menonton Filem")
    else :
        print ("Tidak Boleh Nonton Belum Cukup Umur")

elif kategori == "Dewasa":
    if Usia >= 18:
        print(" Kamu Di izinkan Menonton Karena Udah Legal") 
    else :
        print (" Tidak Boleh Menonton Belum Cukup Umur")
    
