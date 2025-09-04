'''
Soal:

Buatlah program Python yang menerima sebuah angka dari input.
Jika angkanya:

lebih besar dari 100 → cetak "Angka besar"

lebih kecil atau sama dengan 100 → cetak "Angka kecil atau sama dengan 100"
'''

# nilai = int(input("Masukkan angka: "))

# if nilai > 100:
#     print("Angka Besar")
# elif nilai <= 100:
#     print("Angka kecil atau sama dengan 100")
# else:
#     print("angka tidak terdeteksi")
    
    
'''
📌 Soal:
Buat program yang meminta input umur dari pengguna.

Jika umur < 18, tampilkan "Belum cukup umur".

Jika umur >= 18, tampilkan "Sudah cukup umur".
'''

# umur = int(input('Masukkan umur anda: '))
# if umur < 18:
#     print('Belum cukup umur')
# else:
#     print('Sudah cukup umur')
    
'''
📌 Soal (Medium):
Buat program yang meminta input angka dari pengguna.

Jika angka habis dibagi 2, tampilkan "Genap".

Jika angka habis dibagi 3, tampilkan "Kelipatan 3".

Jika angka habis dibagi 2 dan 3 sekaligus, tampilkan "Genap dan Kelipatan 3".

Jika tidak memenuhi semua kondisi di atas, tampilkan "Bukan genap atau kelipatan 3".
'''

# number = int(input('Masukkan angka: '))
# if number % 2 == 0 and number % 3 == 0:
#     print('Genap dan Kelipatan 3')
# elif number % 3 == 0:
#     print('Kelipatan 3')
# elif number % 2 == 0: 
#     print('Genap')
# else:
#     print('Bukan genap dan kelipatan 3')

'''
🎯 Soal If Condition (Medium)

Buat program untuk menentukan kategori nilai ujian.
Aturannya:

Jika nilai 90 – 100 → cetak "A (Sangat Baik)"

Jika nilai 75 – 89 → cetak "B (Baik)"

Jika nilai 60 – 74 → cetak "C (Cukup)"

Jika nilai 40 – 59 → cetak "D (Kurang)"

Jika nilai 0 – 39 → cetak "E (Gagal)"

Jika nilai di luar 0 – 100 → cetak "Nilai tidak valid"
'''
# nilai = int(input('Masukkan nilai murid anda: '))
# if 90 <= nilai <= 100:
#     print('A (Sangat Baik)')
# elif 75 <= nilai <= 89:
#     print('B (Baik)')
# elif 60 <= nilai <= 74:
#     print('C (Cukup)')
# elif 40 <= nilai <= 59:
#     print('D (Kurang)')
# elif 0 <= nilai <= 39:
#     print('E (Gagal)')
# else:
#     print('Nilai tidak valid')


'''
📝 Soal:

Buatlah program untuk mengecek kategori suhu udara:

Jika suhu di bawah 0 → cetak "Beku"

Jika suhu 0 sampai 20 → cetak "Dingin"

Jika suhu 21 sampai 30 → cetak "Sejuk"

Jika suhu 31 sampai 40 → cetak "Panas"

Jika suhu di atas 40 → cetak "Sangat Panas"
'''

# suhu = int(input("Masukkan suhu: "))
# if suhu < 0:
#     print('Beku')
# elif 0 <= suhu <= 20:
#     print('Dingin')
# elif 21 <= suhu <= 30:
#     print('Sejuk')
# elif 31 <= suhu <= 40:
#     print('Panas')
# else:
#     print('Sangat Panas')


'''
📝 Soal:

Buatlah program untuk menentukan kategori usia seseorang berdasarkan input umur:

Jika umur < 0 → cetak "Umur tidak valid"

Jika umur 0 - 5 → cetak "Balita"

Jika umur 6 - 12 → cetak "Anak-anak"

Jika umur 13 - 17 → cetak "Remaja"

Jika umur 18 - 59 → cetak "Dewasa"

Jika umur >= 60 → cetak "Lansia"
'''

# text = 'Python'
# # print(text[0])

# for i in range(len(text)):
#     # print(len(text))
#     print(i, text[i])
    
# users = {'Hans': 'active', 'Éléonore': 'inactive', '景太郎': 'active'}

# active_users = {}
# for user, status in users.items():
#     if status == 'active':
#         active_users[user] = status
#         print(active_users)
#     elif status == 'inactive':
#         # active_users[users] = status
#         print('User tidak aktif')

# for n in range(2, 10):
#     for x in range(2, n):
#         if n % x == 0:
#             print(n, 'equals', x, '*', n//x)
#             break
#     else:
#         # loop fell through without finding a factor
#         print(n, 'is a prime number')