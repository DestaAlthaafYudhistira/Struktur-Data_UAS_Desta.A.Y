class Gudang:
    def __init__(self, barang, nama_gudang, stok):
        self.barang = barang            # ARRAY 1D
        self.nama_gudang = nama_gudang  # ARRAY 1D
        self.stok = stok                # ARRAY 2D: stok[gudang][barang]

    def lihat_stok(self):
        print("\n--- PETA STOK GUDANG ---")
        print(" " * 10, end="")
        for b in self.barang:
            print(f"{b:>8}", end="")
        print()
        for i in range(len(self.nama_gudang)):          # perulangan BARIS
            print(f"{self.nama_gudang[i]:<10}", end="")
            for j in range(len(self.barang)):           # perulangan KOLOM
                print(f"{self.stok[i][j]:>8}", end="")
            print()

    def ubah_stok(self, g, b, jumlah):
        self.stok[g][b] += jumlah       

    def rekap_stok(self):
        print("\n--- REKAP TOTAL STOK (REKURSIF) ---")
        for j in range(len(self.barang)):
            kolom = []
            for i in range(len(self.nama_gudang)):
                kolom.append(self.stok[i][j])
            print(f"{self.barang[j]:<8}: {total_rekursif(kolom):>4}")

        print("\nJejak rekursi untuk stok Beras:")
        kolom = []
        for i in range(len(self.nama_gudang)):
            kolom.append(self.stok[i][0])
        total_rekursif(kolom, 0, True)


# SEARCHING
def binary_search(arr, target, kiri, kanan, langkah=0):
    """Binary search rekursif. Syarat: array sudah urut."""
    if kiri > kanan:                    # base case: tidak ketemu
        return -1, langkah
    tengah = (kiri + kanan) // 2
    langkah += 1
    if arr[tengah] == target:           # base case: ketemu
        return tengah, langkah
    elif target < arr[tengah]:
        return binary_search(arr, target, kiri, tengah - 1, langkah)
    else:
        return binary_search(arr, target, tengah + 1, kanan, langkah)


# REKURSI
def total_rekursif(arr, i=0, tampil=False):
    """Jumlah semua elemen secara rekursif."""
    jarak = "   " * i
    if i == len(arr):                   # base case
        if tampil:
            print(f"{jarak}i={i}: elemen habis -> kembali 0")
        return 0
    if tampil:
        print(f"{jarak}i={i}: {arr[i]} + (total sisanya)")
    hasil = arr[i] + total_rekursif(arr, i + 1, tampil)
    if tampil:
        print(f"{jarak}i={i}: hasil = {hasil}")
    return hasil
