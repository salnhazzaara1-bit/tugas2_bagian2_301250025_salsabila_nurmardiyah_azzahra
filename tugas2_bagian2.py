# Program input data pengguna + menghitung tahun lahir

# Tahun sekarang dianggap 2025
tahun_sekarang = 2025

# Input data dari pengguna
nama = input("Masukkan nama lengkap: ")
umur = int(input("Masukkan umur (tahun): "))
berat = float(input("Masukkan berat badan (kg): "))
status_input = input("Status mahasiswa aktif (True/False): ")

# Mengubah input status ke boolean
status = True if status_input.lower() == "true" else False

# Menghitung tahun lahir
tahun_lahir = tahun_sekarang - umur

# Menampilkan hasil
print("\n=== Data Pengguna ===")
print("Nama:", nama)
print("Umur:", umur, "tahun")
print("Berat badan:", berat, "kg")
print("Status mahasiswa aktif:", status)
print("Anda lahir pada tahun", tahun_lahir)
