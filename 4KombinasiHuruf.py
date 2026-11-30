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

    if (
        pilihan_user == "gunting"
        or pilihan_user == "guntinG"
        or pilihan_user == "guntIng"
        or pilihan_user == "guntInG"
        or pilihan_user == "gunTing"
        or pilihan_user == "gunTinG"
        or pilihan_user == "gunTIng"
        or pilihan_user == "gunTInG"
        or pilihan_user == "guNting"
        or pilihan_user == "guNtinG"
        or pilihan_user == "guNtIng"
        or pilihan_user == "guNtInG"
        or pilihan_user == "guNTing"
        or pilihan_user == "guNTinG"
        or pilihan_user == "guNTIng"
        or pilihan_user == "guNTInG"
        or pilihan_user == "gUnting"
        or pilihan_user == "gUntinG"
        or pilihan_user == "gUntIng"
        or pilihan_user == "gUntInG"
        or pilihan_user == "gUnTing"
        or pilihan_user == "gUnTinG"
        or pilihan_user == "gUnTIng"
        or pilihan_user == "gUnTInG"
        or pilihan_user == "gUNting"
        or pilihan_user == "gUNtinG"
        or pilihan_user == "gUNtIng"
        or pilihan_user == "gUNtInG"
        or pilihan_user == "gUNTing"
        or pilihan_user == "gUNTinG"
        or pilihan_user == "gUNTIng"
        or pilihan_user == "gUNTInG"
        or pilihan_user == "Gunting"
        or pilihan_user == "GuntinG"
        or pilihan_user == "GuntIng"
        or pilihan_user == "GuntInG"
        or pilihan_user == "GunTing"
        or pilihan_user == "GunTinG"
        or pilihan_user == "GunTIng"
        or pilihan_user == "GunTInG"
        or pilihan_user == "GuNting"
        or pilihan_user == "GuNtinG"
        or pilihan_user == "GuNtIng"
        or pilihan_user == "GuNtInG"
        or pilihan_user == "GuNTing"
        or pilihan_user == "GuNTinG"
        or pilihan_user == "GuNTIng"
        or pilihan_user == "GuNTInG"
        or pilihan_user == "GUnting"
        or pilihan_user == "GUntinG"
        or pilihan_user == "GUntIng"
        or pilihan_user == "GUntInG"
        or pilihan_user == "GUnTing"
        or pilihan_user == "GUnTinG"
        or pilihan_user == "GUnTIng"
        or pilihan_user == "GUnTInG"
        or pilihan_user == "GUNting"
        or pilihan_user == "GUNtinG"
        or pilihan_user == "GUNtIng"
        or pilihan_user == "GUNtInG"
        or pilihan_user == "GUNTing"
        or pilihan_user == "GUNTinG"
        or pilihan_user == "GUNTIng"
        or pilihan_user == "GUNTInG"
        or pilihan_user == "gUnting"
        or pilihan_user == "gUntinG"
        or pilihan_user == "gUntIng"
        or pilihan_user == "gUntInG"
        or pilihan_user == "gUnTing"
        or pilihan_user == "gUnTinG"
        or pilihan_user == "gUnTIng"
        or pilihan_user == "gUnTInG"
        or pilihan_user == "guNting"
        or pilihan_user == "guNtinG"
        or pilihan_user == "guNtIng"
        or pilihan_user == "guNtInG"
        or pilihan_user == "guNTing"
        or pilihan_user == "guNTinG"
        or pilihan_user == "guNTIng"
        or pilihan_user == "guNTInG"
        or pilihan_user == "gUnting"
        or pilihan_user == "gUntinG"
        or pilihan_user == "gUntIng"
        or pilihan_user == "gUntInG"
        or pilihan_user == "gUnTing"
        or pilihan_user == "gUnTinG"
        or pilihan_user == "gUnTIng"
        or pilihan_user == "gUnTInG"
        or pilihan_user == "gUNting"
        or pilihan_user == "gUNtinG"
        or pilihan_user == "gUNtIng"
        or pilihan_user == "gUNtInG"
        or pilihan_user == "gUNTing"
        or pilihan_user == "gUNTinG"
        or pilihan_user == "gUNTIng"
        or pilihan_user == "gUNTInG"
        or pilihan_user == "Gunting"
        or pilihan_user == "GuntinG"
        or pilihan_user == "GuntIng"
        or pilihan_user == "GuntInG"
        or pilihan_user == "GunTing"
        or pilihan_user == "GunTinG"
        or pilihan_user == "GunTIng"
        or pilihan_user == "GunTInG"
        or pilihan_user == "GuNting"
        or pilihan_user == "GuNtinG"
        or pilihan_user == "GuNtIng"
        or pilihan_user == "GuNtInG"
        or pilihan_user == "GuNTing"
        or pilihan_user == "GuNTinG"
        or pilihan_user == "GuNTIng"
        or pilihan_user == "GuNTInG"
        or pilihan_user == "GUnting"
        or pilihan_user == "GUntinG"
        or pilihan_user == "GUntIng"
        or pilihan_user == "GUntInG"
        or pilihan_user == "GUnTing"
        or pilihan_user == "GUnTinG"
        or pilihan_user == "GUnTIng"
        or pilihan_user == "GUnTInG"
        or pilihan_user == "GUNting"
        or pilihan_user == "GUNtinG"
        or pilihan_user == "GUNtIng"
        or pilihan_user == "GUNtInG"
        or pilihan_user == "GUNTing"
        or pilihan_user == "GUNTinG"
        or pilihan_user == "GUNTIng"
        or pilihan_user == "GUNTInG"
        or pilihan_user == "GUNTING"
        ):
        print("Anda Memilih", pilihan_user)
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
    elif (
        pilihan_user == "batu"
        or pilihan_user == "batU"
        or pilihan_user == "baTu"
        or pilihan_user == "baTU"
        or pilihan_user == "bAtu"
        or pilihan_user == "bAtU"
        or pilihan_user == "bATu"
        or pilihan_user == "bATU"
        or pilihan_user == "Batu"
        or pilihan_user == "BatU"
        or pilihan_user == "BaTu"
        or pilihan_user == "BaTU"
        or pilihan_user == "BAtu"
        or pilihan_user == "BAtU"
        or pilihan_user == "BATu"
        or pilihan_user == "BATU"
        ):
        print("Anda Memilih", pilihan_user)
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
    elif (
        pilihan_user == "kertas"
        or pilihan_user == "kertaS"
        or pilihan_user == "kertAs"
        or pilihan_user == "kertAS"
        or pilihan_user == "kerTas"
        or pilihan_user == "kerTaS"
        or pilihan_user == "kerTAs"
        or pilihan_user == "kerTAS"
        or pilihan_user == "keRtas"
        or pilihan_user == "keRtaS"
        or pilihan_user == "keRtAs"
        or pilihan_user == "keRtAS"
        or pilihan_user == "keRTas"
        or pilihan_user == "keRTaS"
        or pilihan_user == "keRTAs"
        or pilihan_user == "keRTAS"
        or pilihan_user == "kErtas"
        or pilihan_user == "kErtaS"
        or pilihan_user == "kErtAs"
        or pilihan_user == "kErtAS"
        or pilihan_user == "kErTas"
        or pilihan_user == "kErTaS"
        or pilihan_user == "kErTAs"
        or pilihan_user == "kErTAS"
        or pilihan_user == "kERtas"
        or pilihan_user == "kERtaS"
        or pilihan_user == "kERtAs"
        or pilihan_user == "kERtAS"
        or pilihan_user == "kERTas"
        or pilihan_user == "kERTaS"
        or pilihan_user == "kERTAs"
        or pilihan_user == "kERTAS"
        or pilihan_user == "Kertas"
        or pilihan_user == "KertaS"
        or pilihan_user == "KertAs"
        or pilihan_user == "KertAS"
        or pilihan_user == "KerTas"
        or pilihan_user == "KerTaS"
        or pilihan_user == "KerTAs"
        or pilihan_user == "KerTAS"
        or pilihan_user == "KeRtas"
        or pilihan_user == "KeRtaS"
        or pilihan_user == "KeRtAs"
        or pilihan_user == "KeRtAS"
        or pilihan_user == "KeRTas"
        or pilihan_user == "KeRTaS"
        or pilihan_user == "KeRTAs"
        or pilihan_user == "KeRTAS"
        or pilihan_user == "KErtas"
        or pilihan_user == "KErtaS"
        or pilihan_user == "KErtAs"
        or pilihan_user == "KErtAS"
        or pilihan_user == "KErTas"
        or pilihan_user == "KErTaS"
        or pilihan_user == "KErTAs"
        or pilihan_user == "KErTAS"
        or pilihan_user == "KERtas"
        or pilihan_user == "KERtaS"
        or pilihan_user == "KERtAs"
        or pilihan_user == "KERtAS"
        or pilihan_user == "KERTas"
        or pilihan_user == "KERTaS"
        or pilihan_user == "KERTAs"
        or pilihan_user == "KERTAS"
        ):
        print("Anda Memilih", pilihan_user)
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