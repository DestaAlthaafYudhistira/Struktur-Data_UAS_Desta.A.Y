class Stack:
    def __init__(self, maks):
        self.data = []
        self.top = 0
        self.maks = maks

    def push(self, isi):
        if self.top == self.maks:
            print("Tumpukan penuh...")
            print("Over Flow!")
        else:
            self.data.append(isi)
            self.top += 1

    def pop(self):
        if self.top == 0:
            print("Tumpukan kosong...")
            print("Under Flow!")
            return None
        self.top -= 1
        return self.data.pop()

    def peek(self):
        """Lihat isi paling atas tanpa mengambilnya."""
        if self.top == 0:
            return None
        return self.data[self.top - 1]

    def display(self):
        if self.top == 0:
            print("Belum ada donasi yang bisa dibatalkan.")
        else:
            print("(paling atas = donasi terakhir)")
            for i in range(self.top - 1, -1, -1):
                d = self.data[i]      # d = [gudang, barang, jumlah]
                print(str(i + 1) + ". " + d[0] + " - " + d[1] + " " + str(d[2]))
