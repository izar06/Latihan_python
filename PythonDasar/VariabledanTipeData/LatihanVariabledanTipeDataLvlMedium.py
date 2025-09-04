# # # === Challenge 1: List campuran ===
# # # Buat variabel campuran berisi [25, "Python", True, 3.14]
# # # lalu tampilkan dengan print

# # campuran = [25, 'python', True, 3.14]
# # print(campuran)

# # # === Challenge 2: Akses elemen list ===
# # # Dari variabel daftar_buah = ["apel", "mangga", "jeruk", "pisang"]
# # # tampilkan hanya buah ke-2 (index 1)

# # daftar_buah = ["apel", "mangga", "jeruk", "pisang"]
# # print(daftar_buah[1])

# # # === Challenge 3: Dictionary di dalam list ===
# # # Buat variabel siswa berisi list dengan 2 dictionary:
# # # [
# # #   {"nama": "Andi", "umur": 17},
# # #   {"nama": "Budi", "umur": 18}
# # # ]
# # # lalu tampilkan data Budi saja

# # siswa = [
# #    {"nama": "Andi", "umur": 17},
# #    {"nama": "Budi", "umur": 18}
# #  ]

# # print(siswa[1])

# # # === Challenge 4: List di dalam dictionary ===
# # # Buat variabel kelas berisi dictionary:
# # # {
# # #   "nama_kelas": "12 IPA 1",
# # #   "daftar_siswa": ["Ani", "Siti", "Rudi"]
# # # }
# # # lalu tampilkan daftar_siswa

# # kelas = {
# #    "nama_kelas": "12 IPA 1",
# #    "daftar_siswa": ["Ani", "Siti", "Rudi"]
# #  }

# # print(kelas["daftar_siswa"])

# # # === Challenge 5: Update nilai dictionary ===
# # # Buat variabel biodata = {"nama": "Izar", "umur": 25, "kota": "Depok"}
# # # ubah nilai "kota" menjadi "Jakarta"
# # # lalu tampilkan hasilnya

# # biodata = {"nama": "Izar", "umur": 25, "kota": "Depok"}
# # biodata["kota"] = "Jakarta"
# # print(biodata)


# # ================== Soal yang berbeda ==================

# # === Latihan 1: List angka ===
# # Buat variabel angka berisi [10, 20, 30, 40, 50]
# # - Tampilkan elemen pertama
# # - Tampilkan elemen terakhir

# angka = [10, 20, 30, 40, 50]
# print(angka[0])
# print(angka[4])

# # === Latihan 2: List string ===
# # Buat variabel hewan berisi ["kucing", "anjing", "kelinci"]
# # - Tampilkan hewan kedua (anjing)
# # - Tampilkan panjang list dengan len()

# hewan = ["kucing", "anjing", "kelinci"]
# print(hewan[1])
# print(len(hewan))

# # === Latihan 3: Dictionary sederhana ===
# # Buat variabel mobil berupa dictionary:
# # {
# #   "merk": "Toyota",
# #   "tahun": 2020,
# #   "warna": "hitam"
# # }
# # - Tampilkan hanya nilai merk
# # - Tampilkan hanya nilai tahun

# mobil = {
#   "merk": "Toyota",
#   "tahun": 2020,
#   "warna": "hitam"
# }

# print(mobil["merk"])
# print(mobil["tahun"])

# # === Latihan 4: List of dictionary ===
# # Buat variabel produk berisi list:
# # [
# #   {"nama": "Laptop", "harga": 7500000},
# #   {"nama": "HP", "harga": 3000000},
# #   {"nama": "Tablet", "harga": 2500000}
# # ]
# # - Tampilkan data produk kedua (HP) lengkap
# # - Tampilkan hanya harga Laptop

# produk = [
#   {"nama": "Laptop", "harga": 7500000},
#   {"nama": "HP", "harga": 3000000},
#   {"nama": "Tablet", "harga": 2500000}
# ]

# print(produk[1])
# print(produk[0]["harga"])

# # === Latihan 5: Dictionary dengan list ===
# # Buat variabel sekolah berupa dictionary:
# # {
# #   "nama": "SMA 1 Depok",
# #   "kelas": ["10 IPA", "11 IPS", "12 IPA"]
# # }
# # - Tampilkan nama sekolahnya
# # - Tampilkan kelas terakhir (12 IPA)

# sekolah = {
#   "nama": "SMA 1 Depok",
#   "kelas": ["10 IPA", "11 IPS", "12 IPA"]
# }

# print(sekolah["nama"])
# print(sekolah["kelas"][2])


# # ================== Latihan Baru ==================

# # === Challenge 1: List angka & operasi ===
# # Buat variabel nilai berisi [80, 90, 75, 60, 95]
# # - Tampilkan jumlah semua nilai
# # - Tampilkan nilai rata-rata (jumlah ÷ banyak elemen)
# # - Tampilkan nilai tertinggi

# nilai = [80, 90, 75, 60, 95]
# print(sum(nilai))
# print(int(sum(nilai) / len(nilai)))
# print(max(nilai))

# # === Challenge 2: Dictionary sederhana ===
# # Buat variabel mahasiswa berupa dictionary:
# # {
# #   "nama": "Andi",
# #   "nim": "A12345",
# #   "jurusan": "Informatika",
# #   "ipk": 3.75
# # }
# # - Tampilkan nama dan jurusan
# # - Ubah ipk menjadi 3.9 lalu tampilkan seluruh dictionary

# mahasiswa = {
#   "nama": "Andi",
#   "nim": "A12345",
#   "jurusan": "Informatika",
#   "ipk": 3.75
# }

# print(mahasiswa["nama"])
# print(mahasiswa["jurusan"])
# mahasiswa["ipk"] = 3.9
# print(mahasiswa)

# # === Challenge 3: List of Dictionary (daftar siswa) ===
# # Buat variabel siswa berisi:
# # [
# #   {"nama": "Budi", "nilai": 85},
# #   {"nama": "Siti", "nilai": 90},
# #   {"nama": "Rudi", "nilai": 70}
# # ]
# # - Tampilkan data siswa kedua (Siti) lengkap
# # - Tampilkan hanya nilai Budi
# # - Ubah nilai Rudi menjadi 80, lalu tampilkan list siswa lagi

# siswa = [
#   {"nama": "Budi", "nilai": 85},
#   {"nama": "Siti", "nilai": 90},
#   {"nama": "Rudi", "nilai": 70}
# ]

# print(siswa[1])
# print(siswa[0]["nilai"])
# siswa[2]["nilai"] = 80
# print(siswa)


# # === Challenge 4: Dictionary dengan List ===
# # Buat variabel perpustakaan berupa:
# # {
# #   "nama": "Perpus Kota",
# #   "buku": ["Python Dasar", "Algoritma", "Machine Learning"]
# # }
# # - Tampilkan nama perpustakaannya
# # - Tampilkan buku pertama dan terakhir
# # - Tambahkan buku baru "Data Science" ke dalam list buku, lalu tampilkan lagi

# perpustakaan = {
#   "nama": "Perpus Kota",
#   "buku": ["Python Dasar", "Algoritma", "Machine Learning"]
# }

# print(perpustakaan["nama"])
# print(perpustakaan["buku"][0])
# print(perpustakaan["buku"][2])
# perpustakaan["buku"].append("Data Science")
# print(perpustakaan)
# # === Challenge 5: Nested Dictionary (Dictionary di dalam Dictionary) ===
# # Buat variabel akun berupa:
# # {
# #   "user1": {"nama": "Ani", "saldo": 50000},
# #   "user2": {"nama": "Budi", "saldo": 75000}
# # }
# # - Tampilkan saldo user1
# # - Tambahkan saldo user2 sebesar 25000
# # - Tampilkan dictionary akun setelah update

# akun = {
#   "user1": {"nama": "Ani", "saldo": 50000},
#   "user2": {"nama": "Budi", "saldo": 75000}
# }

# print(akun["user1"]["saldo"])
# akun["user2"]["saldo"] += 25000
# print(akun)


# ================== LATIHAN MIX DATA & MATEMATIKA ==================

# === Challenge 1: List sederhana ===
# Buat variabel buah = ["apel", "pisang", "mangga", "jeruk"]
# - Tampilkan buah pertama
# - Tampilkan buah terakhir


buah = ["apel", "pisang", "mangga", "jeruk"]
print(buah[0])
print(buah[3])


# === Challenge 2: Dictionary sederhana ===
# Buat variabel buku = {"judul": "Belajar Python", "halaman": 120, "penulis": "Budi"}
# - Tampilkan judul bukunya
# - Ubah nilai halaman jadi 150
# - Print kembali dictionary


buku = {"judul": "Belajar Python", "halaman": 120, "penulis": "Budi"}
print(buku["judul"])

buku["halaman"] = 150
print(buku)

# === Challenge 3: Matematika sederhana ===
# Buat variabel a = 12, b = 4
# - Hitung hasil a / b
# - Hitung hasil a * b
# - Tampilkan hasilnya


a = 12
b = 4

print(a / b)
print(a * b)

# === Challenge 4: List of Dictionary ===
# Buat variabel user = [
#   {"nama": "Andi", "usia": 20},
#   {"nama": "Siti", "usia": 22}
# ]
# - Tampilkan data user kedua (Siti)
# - Tampilkan hanya usia Andi


user = [
  {"nama": "Andi", "usia": 20},
  {"nama": "Siti", "usia": 22}
]

print(user[1])
print(user[0]["usia"])


# === Challenge 5: Diskon harga ===
# Buat variabel harga = 100000, diskon = 10  # dalam persen
# - Hitung harga setelah diskon
# - Tampilkan hasilnya


harga = 100000
diskon = 0.10
harga_setelah_diskon = harga - (harga * diskon)
print(harga_setelah_diskon) 
print(harga_setelah_diskon)


# === Challenge 6: Dictionary dengan List ===
# Buat variabel restoran = {
#   "nama": "Warung Makan",
#   "menu": ["Nasi Goreng", "Mie Ayam", "Soto"]
# }
# - Tampilkan nama restorannya
# - Tampilkan menu kedua ("Mie Ayam")

restoran = {
  "nama": "Warung Makan",
  "menu": ["Nasi Goreng", "Mie Ayam", "Soto"]
}

print(restoran["nama"])
print(restoran["menu"][1])