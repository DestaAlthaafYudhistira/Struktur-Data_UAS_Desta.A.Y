class Queue:
    def __init__(self, maks):
        self.data = []
        self.maks = maks

    def enqueue(self, isi):
        if len(self.data) == self.maks:
            print("Antrian penuh!")
            print("Overflow!")
        else:
            self.data.append(isi)

    def dequeue(self):
        if len(self.data) == 0:
            print("Antrian kosong!")
            print("Underflow!")
            return None
        return self.data.pop(0)

    def depan(self):
        """Lihat penerima paling depan tanpa mengeluarkannya."""
        if len(self.data) == 0:
            return None
        return self.data[0]

    def display(self):
        if len(self.data) == 0:
            print("Antrian kosong!")
        else:
            for i in range(len(self.data)):
                print(str(i + 1) + ". " + self.data[i])
