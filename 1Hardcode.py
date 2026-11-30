print("")
print("GAME GUNTING/BATU/KERTAS")
print("")

print("Pilihan Anda:")
print("-Gunting")
print("-Batu")
print("-Kertas")
print("")

pilihan_user = input("Ketik pilihan Anda (Gunting / Batu / Kertas): ")

if pilihan_user == "Gunting":
    print("Anda Memilih Gunting")
    print("CPU Memilih Kertas")
    print("Anda Menang!")
elif pilihan_user == "Batu":
    print("Anda Memilih Batu")
    print("CPU Memilih Batu")
    print("Seri!")
elif pilihan_user == "Kertas":
    print("Anda Memilih Kertas")
    print("CPU Memilih Batu")
    print("Anda Menang!")
else:
    print("Pilihan tidak ada! Silakan ketik Gunting, Batu, atau Kertas.")
