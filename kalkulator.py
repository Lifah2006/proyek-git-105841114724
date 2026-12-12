
# kalkulator.py
# Program Kalkulator Interaktif

def tampilkan_menu():
    print("\n" + "=" * 35)
    print("       KALKULATOR INTERAKTIF")
    print("=" * 35)
    print("1. Penjumlahan")
    print("2. Pengurangan")
    print("3. Perkalian")
    print("4. Pembagian")
    print("5. Keluar")
    print("=" * 35)


# Fungsi untuk memvalidasi input angka
def input_angka(pesan):
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("Input tidak valid! Masukkan angka yang benar.")


def main():
    while True:
        tampilkan_menu()

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            print("\n--- PENJUMLAHAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a + b
            print("Hasil penjumlahan:", hasil)

        elif pilihan == "2":
            print("\n--- PENGURANGAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a - b
            print("Hasil pengurangan:", hasil)

        elif pilihan == "3":
            print("\n--- PERKALIAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")
            hasil = a * b
            print("Hasil perkalian:", hasil)

        elif pilihan == "4":
            print("\n--- PEMBAGIAN ---")
            a = input_angka("Masukkan angka pertama: ")
            b = input_angka("Masukkan angka kedua: ")

            if b == 0:
                print("Error: Tidak dapat membagi dengan nol.")
            else:
                hasil = a / b
                print("Hasil pembagian:", hasil)

        elif pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator.")
            break

        else:
            print("Pilihan tidak valid. Silakan pilih 1-5.")


if __name__ == "__main__":
    main()

