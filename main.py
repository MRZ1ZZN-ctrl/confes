"""
TODO:
- Buatlah sebuah variabel bernama greeting.
- Assign teks "Saya mulai belajar Python!" pada variabel tersebut. 
"""

# TODO: Silakan buat kode Anda di bawah ini.

greeting = "Saya mulai belajar Python!"

# Decimal (tanpa prefix)
decimal = 42
print(f"Decimal: {decimal} (basis 10)")
# Binary dengan prefix 0b
binary = 0b101010  # Ini adalah 42 dalam biner
print(f"Binary: {binary} (0b101010 = {decimal} dalam desimal)")
# Octal dengan prefix 0o
octal = 0o52  # Ini adalah 42 dalam oktal
print(f"Octal: {octal} (0o52 = {decimal} dalam desimal)")
# Hexadecimal dengan prefix 0x
hexadecimal = 0x2A  # Ini adalah 42 dalam heksa
print(f"Hexadecimal: {hexadecimal} (0x2A = {decimal} dalam desimal)")
# Verifikasi bahwa semuanya sama
print(f"\nSemua nilai di atas sama dengan: {decimal}")
