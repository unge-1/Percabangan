Anak_anak = 10000
Remaja = 15000
Dewasa = 25000
Lansia = 0

tiket1 = int(input("Isikan Umur Tiket 1:"))
tiket2 = int(input("Isikan Umur Tiket 2:"))
tiket3 = int(input("Isikan Umur Tiket 3:"))

harga1 = 0
harga2 = 0          
harga3 = 0

if tiket1<12:
    print("Tiket 1: Anak-anak, Harga:", Anak_anak)
    harga1 = Anak_anak
elif tiket1>=12 and tiket1<18:
    print("Tiket 1: Remaja, Harga:", Remaja)
    harga1 = Remaja
elif tiket1>=18 and tiket1<60:
    print("Tiket 1: Dewasa, Harga:", Dewasa)
    harga1 = Dewasa
elif tiket1>=60:
    print("Tiket 1: Lansia, Harga:", Lansia)
    harga1 = Lansia

if tiket2<12:
    print("Tiket 2: Anak-anak, Harga:", Anak_anak)
    harga2 = Anak_anak
elif tiket2>=12 and tiket2<18:
    print("Tiket 2: Remaja, Harga:", Remaja)
    harga2 = Remaja
elif tiket2>=18 and tiket2<60:
    print("Tiket 2: Dewasa, Harga:", Dewasa)
    harga2 = Dewasa
elif tiket2>=60:
    print("Tiket 2: Lansia, Harga:", Lansia)
    harga2 = Lansia

if tiket3<12:
    print("Tiket 3: Anak-anak, Harga:", Anak_anak)
    harga3 = Anak_anak
elif tiket3>=12 and tiket3<18:
    print("Tiket 3: Remaja, Harga:", Remaja)
    harga3 = Remaja
elif tiket3>=18 and tiket3<60:
    print("Tiket 3: Dewasa, Harga:", Dewasa)
    harga3 = Dewasa
elif tiket3>=60:
    print("Tiket 3: Lansia, Harga:", Lansia)
    harga3 = Lansia

total = harga1 + harga2 + harga3
print("Total Harga:", total)