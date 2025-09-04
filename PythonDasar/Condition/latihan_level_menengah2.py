# =============================
# LATIHAN IF/ELIF/ELSE (FOKUS VALIDASI & FALLBACK)
# =============================

# 1. Validasi Input Umur
#    Buat variabel age (integer).
#    - Kalau age < 0 → print "Umur tidak valid"
#    - Kalau age < 18 → print "Akses ditolak (belum cukup umur)"
#    - Kalau age >= 18 dan age <= 60 → print "Akses diterima"
#    - Kalau age > 60 → print "Akses khusus lansia"

age = int(input('Masukkan umur anda: '))
if age < 0:
    print('Umur tidak valid')
elif age < 18:
    print('Akses ditolak (belum cukup umur)')
elif 18 <= age <= 60:
    print('Akses diterima')
else:
    print('Akses khusus lansia')
    
# 2. Validasi Username & Password (fallback)
#    Buat variabel username dan password.
#    - Kalau username kosong → print "Username wajib diisi"
#    - Kalau password kosong → print "Password wajib diisi"
#    - Kalau username == "qa" dan password == "1234" → print "Login Berhasil (QA)"
#    - Kalau username == "dev" dan password == "abcd" → print "Login Berhasil (DEV)"
#    - Selain itu → print "Login gagal"
username = input('Masukkan username')
password = input('Masukkan password')
if not username:
    print('Username wajib diisi')
elif not password:
    print('Password wajib diisi')
elif username == 'qa' and password == '1234':
    print('Login Berhasil (QA')
elif username == 'dev' and password == 'abcd':
    print('Login Berhasil (DEV')
else:
    print('Login Gagal')
# 3. Validasi Nilai Siswa (gabungan kondisi)
#    Buat variabel nilai (0–100).
#    - Kalau nilai >= 90 → print "Lulus dengan predikat A"
#    - Kalau nilai 75–89 → print "Lulus dengan predikat B"
#    - Kalau nilai 60–74 → print "Lulus dengan predikat C"
#    - Kalau nilai 40–59 → print "Remedial"
#    - Kalau nilai < 40 → print "Tidak lulus"
#    - Selain itu (angka di luar 0–100) → print "Input nilai tidak valid"
nilai_siswa = int(input('Masukkan nilai siswa: '))
if 90 <= nilai_siswa <= 100:
    print('Lulus dengan predikat A')
elif 75 <= nilai_siswa <= 89:
    print('Lulus dengan predikat B')
elif 60 <= nilai_siswa <= 74:
    print('Lulus dengan predikat C')
elif 40 <= nilai_siswa <= 59:
    print('Remedial')
elif nilai_siswa < 40:
    print('Tidak lulus')
else:
    print('Input nilai tidak valid')
    