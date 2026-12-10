class Tree:
    def __init__(self, nama, jumlah=0):
        self.nama = nama
        self.jumlah = jumlah        # hanya dipakai oleh daun (nama barang)
        self.anak = []

    def tambah_anak(self, node):
        self.anak.append(node)

    def cari_anak(self, nama):
        for node in self.anak:
            if node.nama == nama:
                return node
        return None

    def hitung_total(self):
        """Rekursif: daun = jumlahnya, bukan daun = total semua anaknya."""
        if len(self.anak) == 0:
            return self.jumlah
        total = 0
        for node in self.anak:
            total += node.hitung_total()
        return total

    def tampil(self, level=0):
        if len(self.anak) == 0:
            print("   " * level + "- " + self.nama + ": " + str(self.jumlah))
        else:
            print("   " * level + "- " + self.nama + " (total " + str(self.hitung_total()) + ")")
            for node in self.anak:
                node.tampil(level + 1)
