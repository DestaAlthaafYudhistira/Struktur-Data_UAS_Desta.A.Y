class Queue:
    def __init__(self, maks):
        self.data = []
        self.head = 0
        self.tail = 0
        self.maks = maks

    def enqueue(self, isi):
        if self.tail == self.maks:
            print("Antrian penuh!")
            print("Overflow!")
        else:
            self.data.append(isi)
            self.tail += 1

    def dequeue(self):
        if self.head == self.tail:
            print("Antrian kosong!")
            print("Underflow!")
            return None
        isi = self.data[self.head]
        self.head += 1
        return isi

    def display(self):
        if self.head == self.tail:
            print("Antrian kosong!")
        else:
            for i in range(self.head, self.tail):
                print(str(i - self.head + 1) + ". " + str(self.data[i]))
