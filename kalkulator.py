
# kalkulator.py
# Program Kalkulator Interaktif

def tampilkan_menu():
    print("\n" + "=" * 40)
    print("       KALKULATOR INTERAKTIF")
    print("=" * 40)
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Riwayat Perhitungan")
    print("6. Keluar")
    print("=" * 40)


# Fungsi untuk memvalidasi input angka
def input_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar.")


# Fungsi untuk menampilkan riwayat perhitungan
def tampilkan_riwayat(riwayat):
    print("\n--- RIWAYAT PERHITUNGAN ---")

    if not riwayat:
        print("Belum ada riwayat perhitungan.")
    else:
        for nomor, catatan in enumerate(riwayat, start=1):
            print(f"{nomor}. {catatan}")


def main():
    riwayat = []

    while True:
        tampilkan_menu()

        pilihan = input("Pilih menu (1-6): ")

        if pilihan == "1":
            print("\n--- PENJUMLAHAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a + b

            print("Hasil penjumlahan:", hasil)
            riwayat.append(f"{a} + {b} = {hasil}")

        elif pilihan == "2":
            print("\n--- PENGURANGAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a - b

            print("Hasil pengurangan:", hasil)
            riwayat.append(f"{a} - {b} = {hasil}")

        elif pilihan == "3":
            print("\n--- PERKALIAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a * b

            print("Hasil perkalian:", hasil)
            riwayat.append(f"{a} x {b} = {hasil}")

        elif pilihan == "4":
            print("\n--- PEMBAGIAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")

            if b == 0:
                print("Error: Tidak dapat membagi dengan nol.")
            else:
                hasil = a / b
                print("Hasil pembagian:", hasil)
                riwayat.append(f"{a} / {b} = {hasil}")

        elif pilihan == "5":
            tampilkan_riwayat(riwayat)

        elif pilihan == "6":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih 1-6.")


if __name__ == "__main__":
    main()

