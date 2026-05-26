from sollar import sollar,diesel
while True:
    print("menu")
    print("1.Solar")
    print("2.diesel")
    print("3.selesai")
    pilihan=input("pilih menu:")

    match pilihan:
        case "1":
            waktu_pemakaian=int(input("masukkan waktu pemakaian: "))
            lampu_jalan = sollar("mesin pompa air", waktu_pemakaian)
            lampu_jalan.gunakan_baterai()
            baterai=input ("apakah ingin charge baterai?:")
            print(f"sisa baterai setelah di gunakan:{lampu_jalan.sisa_baterai()}&")
            if baterai == "ya":
                baterai=int (input("masukkan daya yang ingin di charge:"))
                lampu_jalan.charge_baterai(baterai)
            lampu_jalan.status()

        case "2":
            waktu_pemakaian=int(input("masukkan waktu pemakaian: "))
            Mesin_pompa_air = diesel("mesin pompa air", waktu_pemakaian)
            Mesin_pompa_air.gunakan_bahan_bakar()
            bahan_bakar=input ("apakah ingin menambahkan bahan bakar:")
            print(f"sisa bahan bakar setelah di gunakan:{Mesin_pompa_air.sisa_bahan_bakar()}%")
            if bahan_bakar == "ya":
                bahan_bakar_isi=int (input("masukkan bahan bakar yang ingin diisi:"))
                Mesin_pompa_air.tambah_bahan_bakar(bahan_bakar_isi)
            Mesin_pompa_air.status()
        case "3":
            break
        case _ :
            print("pilihan tidak valid")
