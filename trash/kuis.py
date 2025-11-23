import random
from trash.soal_list import pertanyaan

skor = 0
life = 3
nomor = 1


print("***** - Welcome To Kuis Game - *****")
print("Siapa Nama Anda?...")
nama = input("Nama saya :")
print(f"Hai {nama} kamu mau main kuis dengan tema apa?")
pilihan = input("A = Ips X Sejarah \n B = Matematika \n C = Teknologi \n D = Astronomi").upper()

soal_terpilih = pertanyaan[pilihan]

random.shuffle(soal_terpilih)

for data in soal_terpilih:
    print("soal ke ", nomor)
    print(data["soal"])
    jawaban = input("Jawaban: ")
    if jawaban.strip().upper() == data["jawaban"].strip().upper():
        print("jawaban anda benar!")
        skor += 1
        nomor += 1
    else:
        print("jawaban anda salah!")
        life -= 1
        print("Sisa nyawa", life)
        if life == 0:
            print("Maaf Nyawa Anda Habis :) Silah kan coba lagi!")
            break
    
print("Program Selesai")
print("skor akhir ", nama, ":", skor, "/", len(soal_terpilih))

with open("skor.txt", "a", encoding="utf-8") as file:
    file.write(f"Skor {nama}: {skor}\n")
    