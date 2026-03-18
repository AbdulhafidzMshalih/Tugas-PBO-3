nama = input  ("masukkan nama :")
with open ("guest.txt", "w") as file:
    file.write(nama)