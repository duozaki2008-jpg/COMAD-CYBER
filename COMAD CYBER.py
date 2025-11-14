#Program penghitungan laba dan rugi usaha
while True:
    print("\n=== PROGRAM HITUNG LABA RUGI ===")
    print("1. Hitung Laba/Rugi")
    print("2. Keluar")

    pilihan = input("Pilih menu (1/2): ")

    if pilihan == "1":
        modal = float(input("Masukkan modal usaha (Rp): "))
        pengeluaran = float(input("Masukkan total pengeluaran (Rp): "))
        pendapatan = float(input("Masukkan total pendapatan (Rp): "))

        laba_rugi = pendapatan - (modal + pengeluaran)

        print("\n=== HASIL ===")
        if laba_rugi > 0:

            print(f"Laba: Rp {laba_rugi}")
        elif laba_rugi < 0:
            print(f"Rugi: Rp {abs(laba_rugi)}")
        else:
            print("Balik Modal (Tidak untung, tidak rugi)")

    elif pilihan == "2":
        print("Program selesai. Terima kasih!")
        break

    else:
        print("Pilihan tidak valid!")
