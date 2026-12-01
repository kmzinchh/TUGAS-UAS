
# SISTEM INFORMASI AKADEMIK MAHASISWA
# DAN SISTEM KEUANGAN

mahasiswa = {}
matakuliah = {}
nilai = {}
transaksi = []

while True:
    print("\n===== MENU UTAMA =====")
    print("1. Data Mahasiswa")
    print("2. Data Mata Kuliah")
    print("3. Input Nilai")
    print("4. Pencarian Akademik")
    print("5. Laporan Akademik")
    print("6. Sistem Keuangan")
    print("0. Keluar")

    menu = input("Pilih menu: ")

    # DATA MAHASISWA
    if menu == "1":
        print("\n1. Tambah Mahasiswa")
        print("2. Ubah Mahasiswa")
        print("3. Lihat Mahasiswa")

        pilih = input("Pilih: ")

        if pilih == "1":
            npm = input("NPM: ")
            nama = input("Nama: ")
            jurusan = input("Jurusan: ")

            mahasiswa[npm] = [nama, jurusan]
            print("Data berhasil ditambahkan!")

        elif pilih == "2":
            npm = input("Masukkan NPM: ")

            if npm in mahasiswa:
                mahasiswa[npm][0] = input("Nama baru: ")
                mahasiswa[npm][1] = input("Jurusan baru: ")
                print("Data berhasil diubah!")
            else:
                print("Mahasiswa tidak ditemukan!")

        elif pilih == "3":
            for npm, data in mahasiswa.items():
                print(npm, data)

    # DATA MATA KULIAH
    elif menu == "2":
        kode = input("Kode mata kuliah: ")
        nama = input("Nama mata kuliah: ")
        sks = int(input("Jumlah SKS: "))

        matakuliah[kode] = [nama, sks]
        print("Mata kuliah berhasil ditambahkan!")

    # INPUT NILAI
    elif menu == "3":
        npm = input("NPM mahasiswa: ")
        kode = input("Kode mata kuliah: ")

        if npm in mahasiswa and kode in matakuliah:
            tugas = float(input("Nilai tugas: "))
            kuis = float(input("Nilai kuis: "))
            uts = float(input("Nilai UTS: "))
            uas = float(input("Nilai UAS: "))

            akhir = (
                tugas * 0.20 +
                kuis * 0.10 +
                uts * 0.30 +
                uas * 0.40
            )

            if akhir >= 85:
                huruf = "A"
            elif akhir >= 75:
                huruf = "B"
            elif akhir >= 65:
                huruf = "C"
            elif akhir >= 50:
                huruf = "D"
            else:
                huruf = "E"

            if akhir >= 60:
                status = "LULUS"
            else:
                status = "TIDAK LULUS"

            nilai[(npm, kode)] = [akhir, huruf, status]
            print("Nilai berhasil disimpan!")

        else:
            print("Mahasiswa atau mata kuliah tidak ditemukan!")

    # PENCARIAN AKADEMIK
    elif menu == "4":
        cari = input("Masukkan NPM atau nama: ")

        for npm, data in mahasiswa.items():
            if cari == npm or cari.lower() == data[0].lower():
                print("NPM:", npm)
                print("Nama:", data[0])
                print("Jurusan:", data[1])

                for (n, k), hasil in nilai.items():
                    if n == npm:
                        print("Mata kuliah:", matakuliah[k][0])
                        print("Nilai akhir:", hasil[0])
                        print("Nilai huruf:", hasil[1])
                        print("Status:", hasil[2])

    # LAPORAN AKADEMIK
    elif menu == "5":
        npm = input("Masukkan NPM: ")

        if npm in mahasiswa:
            print("\n===== LAPORAN AKADEMIK =====")
            print("Nama:", mahasiswa[npm][0])
            print("NPM:", npm)
            print("Jurusan:", mahasiswa[npm][1])

            for (n, k), hasil in nilai.items():
                if n == npm:
                    print("----------------------")
                    print("Mata kuliah:", matakuliah[k][0])
                    print("SKS:", matakuliah[k][1])
                    print("Nilai akhir:", hasil[0])
                    print("Nilai huruf:", hasil[1])
                    print("Status:", hasil[2])
        else:
            print("Mahasiswa tidak ditemukan!")

    # SISTEM KEUANGAN
    elif menu == "6":
        print("\n===== SISTEM KEUANGAN =====")
        print("1. Pemasukan")
        print("2. Pengeluaran")
        print("3. Lihat Saldo")

        pilih = input("Pilih: ")

        if pilih == "1":
            jumlah = float(input("Jumlah pemasukan: "))
            kategori = input("Kategori: ")

            transaksi.append([jumlah, kategori, "Masuk"])
            print("Pemasukan berhasil dicatat!")

        elif pilih == "2":
            jumlah = float(input("Jumlah pengeluaran: "))
            kategori = input("Kategori: ")

            transaksi.append([jumlah, kategori, "Keluar"])
            print("Pengeluaran berhasil dicatat!")

        elif pilih == "3":
            masuk = 0
            keluar = 0

            print("\n===== RIWAYAT TRANSAKSI =====")

            for t in transaksi:
                print(t[1], t[0], t[2])

                if t[2] == "Masuk":
                    masuk += t[0]
                else:
                    keluar += t[0]

            print("Total pemasukan:", masuk)
            print("Total pengeluaran:", keluar)
            print("Saldo:", masuk - keluar)

    # KELUAR
    elif menu == "0":
        print("Terima kasih!")
        break

    else:
        print("Menu tidak tersedia!")
