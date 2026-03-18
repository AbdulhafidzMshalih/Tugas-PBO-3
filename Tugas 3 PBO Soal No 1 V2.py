while True:
    nama = input ("masukkan nama :(ketik 'q' untuk keluar)")
    if nama == 'q':
        break
    with open("guest_book.txt", "a") as file:
        file.write(nama + "\n")