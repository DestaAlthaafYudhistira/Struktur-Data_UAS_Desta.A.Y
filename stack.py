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

    def display(self):
        if self.top == 0:
            print("Riwayat donasi masih kosong!")
        else:
            print("(paling atas = donasi terakhir)")
            for i in range(self.top - 1, -1, -1):
                d = self.data[i]
                print("Riwayat ke-" + str(i + 1) + ": " + d[0] + " " + str(d[1]) + " unit")
