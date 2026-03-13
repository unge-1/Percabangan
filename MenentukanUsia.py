usia = int (input("Masukkan usia Anda: "))
anak_anak = 0 
remaja = 0
dewasa = 0

if usia > 0 and usia <= 13:
    print(" Kamu itu anak-anak")
elif usia > 13 and usia <= 17:
    print(" Dirimu itu remaja")
elif usia > 17 and usia <= 60:
    print("Kamu dewasa")
else:
    print("Anda sudah lansia")