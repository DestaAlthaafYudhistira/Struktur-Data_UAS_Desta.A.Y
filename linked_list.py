class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def tambah_depan(self, data):
        baru = Node(data)
        baru.next = self.head          # node baru menunjuk ke node lama
        self.head = baru

    def tampil(self):
        now = self.head
        if now == None:
            print("Riwayat masih kosong!")
        nomor = 1
        while now != None:
            print(str(nomor) + ". " + now.data)
            now = now.next
            nomor += 1
