# Tipe data 
'''
TEXT TYPE: str
NUMBER: int, float
STORE DATA TYPES: LIST, TUPLE, SET, DICT
BOOLEAN TYPE: BOOLEAN
'''

# Type data number
x = 1   #int
y = 2.3 #float
z = 4j  #complex

# Type data string
'''
String adalah tipe data berupa rangkaian (Sequence) yang
anggotanya berurut (ordered), dan memiliki indeks.
'''

print('izar')
print("anam")

a = "Izar"
print(a)

b = """
Lorem ipsum, dolor sit amet consectetur adipisicing elit.
Vitae voluptatibus libero eveniet at esse earum nemo. 
Possimus ratione omnis nulla.
"""
print(b)

#tiap karakter pada string dapat di ambil sesuai indexnya
c = "Tuan Sugeng"
print(c[0])

#Char pada string dapat di-iterasi
for x in 'broto':
    print(x)
    
# Jumlah char pada suatu string dapat ditampilkan
d = 'Udin'
print(len(d))