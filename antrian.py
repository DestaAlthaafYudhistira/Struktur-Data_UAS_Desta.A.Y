class Queue:
    def __init__(self, maks):
        self.data = [None] * maks
        self.maks = maks
        self.head = 0
        self.rear = 0
        self.jumlah = 0

    def isEmpty(self):
        return self.jumlah == 0

    def isFull(self):
        return self.jumlah == self.maks

    def enqueue(self, isi):
        if self.isFull():
            print("Antrian penuh!")
            return
        self.data[self.rear] = isi
        self.rear = (self.rear + 1) % self.maks
        self.jumlah += 1

    def dequeue(self):
        if self.isEmpty():
            print("Antrian kosong!")
            return None
        nilai = self.data[self.head]
        self.data[self.head] = None
        self.head = (self.head + 1) % self.maks
        self.jumlah -= 1
        return nilai

    def depan(self):
        if self.isEmpty():
            return None
        return self.data[self.head]

    def display(self):
        if self.isEmpty():
            print("Antrian kosong!")
            return
        for i in range(self.jumlah):
            indeks = (self.head + i) % self.maks
            print(str(i + 1) + ". " + str(self.data[indeks]))