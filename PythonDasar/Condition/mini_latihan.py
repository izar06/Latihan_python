# =============================
# LATIHAN IF/ELIF/ELSE
# =============================

# 1. Buat variabel nilai (integer).
#    Kalau nilai >= 85 → print "A"
#    Kalau nilai >= 70 → print "B"
#    Kalau nilai >= 55 → print "C"
#    Selain itu → print "D"

nilai = int(input('Masukkan Nilai: ')) # -> ini saya tambahkan input ya agar isi nilai dynamis
if nilai >= 85:
    print('A')
elif nilai >= 70:
    print('B')
elif nilai >= 55:
    print('C')
else:
    print('D')

# 2. Buat variabel age dan is_member.
#    - Kalau age >= 18 dan is_member True → print "Akses Premium"
#    - Kalau age >= 18 tapi bukan member → print "Akses Standard"
#    - Kalau umur < 18 → print "Akses Ditolak"

age = int(input('Masukkan umur: '))
is_member = True
if age >= 18 and is_member == True:
    print('Akses Premium')
elif age >= 18 and is_member == False:
    print('Akses Standard')
else:
    print('Akses Ditolak')

# 3. Simulasi API test.
#    Buat variabel status_code.
#    - Kalau status_code == 200 → print "PASS"
#    - Kalau status_code == 400 atau 404 → print "Client Error"
#    - Kalau status_code == 500 → print "Server Error"
#    - Selain itu → print "Unknown"

status_code = int(input('Masukkan Status Code: '))
if status_code == 200:
    print('PASS')
elif status_code == 400 or status_code == 404:
    print('Client Error')
elif status_code == 500:
    print('Server Error')
else:
    print('Unknown')
