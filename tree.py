class Tree:
    def __init__(self, nama):
        self.nama = nama
        self.anak = []

    def tambah_anak(self, node):
        self.anak.append(node)

    def tampil(self, level=0):
        print("   " * level + "- " + self.nama)
        for node in self.anak:
            node.tampil(level + 1)
