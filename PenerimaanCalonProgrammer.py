nilai_coding = int(input("Masukan nilai coding:"))
nilai_interview = str(input("Masukan nilai interview A/B/C :"))

# penilaian coding
if nilai_coding >= 80:
    hasil_coding = "LOLOS"
elif nilai_coding >= 60 and nilai_coding < 80:
    hasil_coding = "DIPERTIMBANGKAN"
else:    
    hasil_coding = "GAGAL"
print("Hasil coding:", hasil_coding)

# penilaian interview
if nilai_interview == "A" or nilai_interview == "B":
    hasil_interview = "LOLOS"
else: 
    hasil_interview = "KAMU GAGAL"
print("Hasil interview:", hasil_interview)

if (hasil_coding =="LOLOS" or  hasil_coding == "DIPERTIMBANGKAN") and hasil_interview == "LOLOS":
    print("Selamat! kamu berhasil jadi Programmer")
else:
    print("MAAF, Kamu Belum Berhasil jadi Programmer")