# =============================
# LATIHAN IF/ELIF/ELSE (LEVEL MENENGAH)
# =============================

# 1. Sistem Penilaian Ujian
#    Buat variabel nilai (0–100).
#    - Jika nilai >= 90 dan <= 100 → print "A (Excellent)"
#    - Jika nilai >= 75 dan < 90 → print "B (Good)"
#    - Jika nilai >= 60 dan < 75 → print "C (Fair)"
#    - Jika nilai >= 0 dan < 60 → print "D (Poor)"
#    - Selain itu (angka di luar range 0–100) → print "Nilai tidak valid"

nilai = int(input('Masukkan Nilai: '))
if 90 <= nilai <= 100:
    print('A (Excellent)')
elif 75 <= nilai < 90:
    print('B (Good)')
elif 60 <= nilai < 75:
    print('C (Fair)')
elif 0 <= nilai < 60:
    print('D (Poor)')
else:
    print('Nilai tidak valid')

# 2. Login Simulation
#    Buat variabel username dan password.
#    - Jika username == "admin" dan password == "1234" → print "Login Berhasil (Admin)"
#    - Jika username == "guest" dan password kosong → print "Login Berhasil (Guest)"
#    - Jika username ada isinya tapi password salah → print "Password Salah"
#    - Jika username kosong → print "Username wajib diisi"

username = input('Masukkan Username: ')
password = input('Masukkan Password: ')
if username == 'admin' and password == '1234':
    print('Login Berhasil (Admin)')
elif username == 'guest' and password == '':
    print('Login Berhasil (Guest)')
elif password == 'salah':
    print('Password Salah')
elif username == '':
    print('Username Wajib diisi')


# 3. Diskon Belanja
#    Buat variabel total_belanja (integer).
#    - Jika total_belanja >= 500_000 dan member == True → diskon 20%
#    - Jika total_belanja >= 500_000 dan bukan member → diskon 10%
#    - Jika total_belanja < 500_000 tapi member == True → diskon 5%
#    - Selain itu → tidak ada diskon
#    Tampilkan hasil "Total belanja sebelum: X, diskon: Y, bayar: Z"

total_belanja = int(input('Masukkan total belanja: '))
member = True
if total_belanja >= 500000 and member:
    total_diskon = '20%'
    diskon = int(total_belanja * 0.20)
    bayar = int(total_belanja - diskon)
    print(f'Total belanja sebelum: {total_belanja}, diskon: {total_diskon}, bayar: {bayar}')
elif total_belanja >= 500000 and not member:
    total_diskon1 = '10%'
    diskon1 = int(total_belanja * 0.10)
    bayar1 = int(total_belanja - diskon1)
    print(f'Total belanja sebelum: {total_belanja}, diskon: {total_diskon1}, bayar: {bayar1}')
elif total_belanja < 500000 and member:
    total_diskon2 = '5%'
    diskon2 = int(total_belanja * 0.05)
    bayar2 = int(total_belanja - diskon2)
    print(f'Total belanja sebelum: {total_belanja}, diskon: {total_diskon2}, bayar: {bayar2}')
else:
    print('Tidak ada diskon')
# 4. Validasi API Response
#    Buat variabel status_code dan response_time.
#    - Jika status_code == 200 dan response_time < 1000 → print "PASS"
#    - Jika status_code == 200 tapi response_time >= 1000 → print "SLOW"
#    - Jika status_code == 400 atau 404 → print "Client Error"
#    - Jika status_code == 500 → print "Server Error"
#    - Selain itu → print "Unknown"

status_code = int(input('Masukkan status code: '))
response_time = int(input('Masukkan response time: '))

if status_code == 200 and response_time < 1000:
    print('PASS')
elif status_code == 200 and response_time >= 1000:
    print('SLOW')
elif status_code in (400, 404):
    print('Client Error')
elif status_code == 500:
    print('Server Error')
else:
    print('Unknown')