from random import randint

print("")
print("GAME GUNTING/BATU/KERTAS")
print("")

print("Pilihan Anda:")
print("-Gunting")
print("-Batu")
print("-Kertas")
print("")

pilihan = ["Gunting", "Batu", "Kertas"]
indeks_cpu = randint(0, 2)
pilihan_cpu = pilihan[indeks_cpu]

pilihan_user = input("Ketik pilihan Anda (Gunting / Batu / Kertas): ")

if pilihan_user == "Gunting":
    print("Anda Memilih Gunting")
    print("CPU Memilih", pilihan_cpu)
    if pilihan_cpu == "Kertas":
        print("Anda Menang!")
    elif pilihan_cpu == "Gunting":
        print("Seri!")
    else:
        print("Anda Kalah!")
elif pilihan_user == "Batu":
    print("Anda Memilih Batu")
    print("CPU Memilih", pilihan_cpu)
    if pilihan_cpu == "Gunting":
        print("Anda Menang!")
    elif pilihan_cpu == "Batu":
        print("Seri!")
    else:
        print("Anda Kalah!")
elif pilihan_user == "Kertas":
    print("Anda Memilih Kertas")
    print("CPU Memilih", pilihan_cpu)
    if pilihan_cpu == "Batu":
        print("Anda Menang!")
    elif pilihan_cpu == "Kertas":
        print("Seri!")
    else:
        print("Anda Kalah!")
else:
    print("Pilihan tidak ada! Silakan ketik Gunting, Batu, atau Kertas.")

    