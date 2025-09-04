# Python Operators/Operator logika
# AND: akan menghasilkan nilai True apabila kedua statement benar
# Example logika AND No 1
'''
if kondisi1:
    # blok kode kalau kondisi1 True
elif kondisi2:
    # blok kode kalau kondisi2 True
else:
    # blok kode kalau semua kondisi False
'''

# Example
nilai = 75

if nilai >= 80:
    print("Grade A")
elif nilai >= 70:
    print("Grade B")
else:
    print("Grade C")

# Contoh penerapan di QA
status_code = 404

if status_code == 200:
    print("SUCCESS: API jalan normal")
elif status_code == 400:
    print("BAD REQUEST: input salah")
elif status_code == 500:
    print("SERVER ERROR: ada bug di backend")
else:
    print(f"UNKNOWN STATUS: {status_code}")

# Contoh dengan Multiple Condition (pakai and, or)
username = "qa_engineer"
password = "123456"

if username == "qa_engineer" and password == "123456":
    print("Login berhasil")
else:
    print("Login gagal")


# Nested If (percabangan di dalam percabangan)
umur = 20
is_student = True

if umur >= 18:
    if is_student:
        print("Diskon 50% untuk mahasiswa")
    else:
        print("Harga normal")
else:
    print("Belum cukup umur")



x = 2
if x<5 and x<10:
    print("benar")
else:
    print("salah")


# Example logika AND No 2
y = 10
if 5 < y > 7:
    print('benar')
else:
    print("salah")

# OR: akan menghasilkan nilai True apabila satu statement benar
# Example Logika OR
z = 3
if z < 3 or z > 3:
    print("benar")
else:
    print("salah")

# NOT: akan menghasilkan nilai False apabila menghasilkan benar
# Example Logika NOT No 1
i = 5
if not(i == 5 and i < 4 and i < 2):
    print("Benar")
else:
    print("Salah")

if i != 5:
    print("benar")
else:
    print("salah")
    

# =========== Materi Condition / IF Statement =============
a = 50
b = 30

if b >a:
    print("b lebih besar dari a")
elif a == b:
    print("a dan b sama")
else:
    print("a Lebih besar dari b")