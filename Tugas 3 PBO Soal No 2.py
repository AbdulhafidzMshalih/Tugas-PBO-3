while True:
    try:
        a = input("Masukkan angka pertama: ")
        if a == 'q':
            break
        b = input("Masukkan angka kedua: ")
        
        hasil = int(a) + int(b)
        print("Hasil:", hasil)
    
    except ValueError:
        print("Input harus berupa angka!") 