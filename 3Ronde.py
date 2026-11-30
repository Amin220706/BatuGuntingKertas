from random import randint

print("")
print("GAME GUNTING/BATU/KERTAS")
print("")

print("Pilihan Anda:")
print("-Gunting")
print("-Batu")
print("-Kertas")
print("")

jumlah_ronde = int(input("Masukkan jumlah ronde: "))
menang = 0
seri = 0
kalah = 0

pilihan = ["Gunting", "Batu", "Kertas"]

for ronde in range(1, jumlah_ronde + 1):
    print("")
    print("Ronde ke-", ronde)

    pilihan_user = input("Ketik pilihan Anda (Gunting / Batu / Kertas): ")

    indeks_cpu = randint(0, 2)
    pilihan_cpu = pilihan[indeks_cpu]

    if pilihan_user == "Gunting":
        print("Anda Memilih Gunting")
        print("CPU Memilih", pilihan_cpu)
        if pilihan_cpu == "Kertas":
            print("Anda Menang!")
            menang += 1
        elif pilihan_cpu == "Gunting":
            print("Seri!")
            seri += 1
        else:
            print("Anda Kalah!")
            kalah += 1
    elif pilihan_user == "Batu":
        print("Anda Memilih Batu")
        print("CPU Memilih", pilihan_cpu)
        if pilihan_cpu == "Gunting":
            print("Anda Menang!")
            menang += 1
        elif pilihan_cpu == "Batu":
            print("Seri!")
            seri += 1
        else:
            print("Anda Kalah!")
            kalah += 1
    elif pilihan_user == "Kertas":
        print("Anda Memilih Kertas")
        print("CPU Memilih", pilihan_cpu)
        if pilihan_cpu == "Batu":
            print("Anda Menang!")
            menang += 1
        elif pilihan_cpu == "Kertas":
            print("Seri!")
            seri += 1
        else:
            print("Anda Kalah!")
            kalah += 1
    else:
        print("Pilihan tidak ada! Silakan ketik Gunting, Batu, atau Kertas.")

print("")
print("Untuk hasil yaitu menang", menang, "kali, seri", seri, "kali, kalah", kalah, "kali.")