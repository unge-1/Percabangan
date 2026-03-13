Nomor_punggung = int(input("Masukan Nomor Punggung Pemain : "))

# target attacker
if Nomor_punggung % 2 == 0:
    print("Nomor punggung", Nomor_punggung, "adalah Posisi Target Attacker")
else : 
    print("Bukan posisi Target attacker")

# capten team
if Nomor_punggung % 2 == 0 and Nomor_punggung >= 50 and Nomor_punggung <= 100:
    print ("Nomor Punggung", Nomor_punggung,"Berhak dipilih menjadi Captain Team")
else :
    print ("Tidak berhak dipilih sebagai Captain Team")

# defender
if Nomor_punggung % 2 != 0 :
    print ("Nomor Punggung",Nomor_punggung,"Posisi defender")
else :
    print ("Bukan Posisi defender")

#Playmaker
if Nomor_punggung % 2 != 0 and Nomor_punggung > 90: 
    print ("Nomor Punggung",Nomor_punggung, "Posisi Playmaker ")
else :
    print("Bukan Posisi Playmaker")
    
#keeper
if Nomor_punggung % 2 !=0 and Nomor_punggung % 3 == 0 and Nomor_punggung % 5 == 0:
    print("Posisi: Keeper")
else:
    print("Bukan Keeper")