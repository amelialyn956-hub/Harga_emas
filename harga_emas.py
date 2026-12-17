import matplotlib.pyplot as plt

berat = [0.5, 1, 2, 3, 5, 10]
harga = [1279000, 2458000, 4856000, 7259000, 12065000, 24075000]
plt.plot(berat, harga, marker='o', color='gold', linewidth=3)
plt.title("Harga Emas Antam ASLI - 17 Des 2026")
plt.xlabel("Berat (gram)")
plt.ylabel("Harga (Rp)")
plt.grid(True, linestyle='--')
plt.savefig("/storage/emulated/0/Download/harga_emas.png")
plt.show( )

print("Harga 1 gram hari ini: Rp 2.458.000")
print("Kemarin Rabu: Rp 2.483.000")
print("Turun Rp 25.000!")





