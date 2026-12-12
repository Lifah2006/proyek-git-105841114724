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


def main():
    while True:
        tampilkan_menu()

        pilihan = input("Pilih menu (1-5): ")

        if pilihan == "1":
            print("Menu Penjumlahan dipilih.")
        elif pilihan == "2":
            print("Menu Pengurangan dipilih.")
        elif pilihan == "3":
            print("Menu Perkalian dipilih.")
        elif pilihan == "4":
            print("Menu Pembagian dipilih.")
        elif pilihan == "5":
            print("Terima kasih telah menggunakan kalkulator.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih 1-5.")


if __name__ == "__main__":
    main()
