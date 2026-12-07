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

    def hapus_depan(self):
        if self.head == None:
            return None
        data = self.head.data
        self.head = self.head.next
        return data

    def tampil(self):
        now = self.head
        if now == None:
            print("Daftar donasi kosong!")
        while now != None:
            d = now.data
            print("  " + d[0].ljust(8) + str(d[1]).rjust(4) + " unit   sisa " + str(d[2]).rjust(3) + " hari")
            now = now.next
