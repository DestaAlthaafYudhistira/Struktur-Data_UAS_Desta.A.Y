# PANGANKITA - Gudang Bantuan Sembako
from gudang import Gudang, binary_search
from stack import Stack
from antrian import Queue
from linked_list import LinkedList

# ---------- DATA AWAL ----------
barang = ["Beras", "Gula", "Mie", "Minyak", "Telur"]   # harus urut (untuk binary search)
nama_gudang = ["Gudang A", "Gudang B"]
stok = [[100, 30, 80, 50, 40],     # Gudang A
        [60,  20, 40, 25, 15]]     # Gudang B

# DICTIONARY: katalog barang
katalog = {
    "Beras":  {"kategori": "Karbohidrat", "satuan": "kg"},
    "Gula":   {"kategori": "Pemanis",     "satuan": "kg"},
    "Mie":    {"kategori": "Karbohidrat", "satuan": "bungkus"},
    "Minyak": {"kategori": "Lemak",       "satuan": "liter"},
    "Telur":  {"kategori": "Protein",     "satuan": "butir"},
}

# TREE (dictionary bersarang): hierarki kategori
tree = {
    "Sembako": {
        "Karbohidrat": {"Beras": {}, "Mie": {}},
        "Protein":     {"Telur": {}},
        "Lemak":       {"Minyak": {}},
        "Pemanis":     {"Gula": {}},
    }
}

# OBJEK
gudang = Gudang(barang, nama_gudang, stok)
riwayat = Stack(10)             # stack: riwayat donasi
antrian = Queue(10)             # queue: antrian penerima
daftar_donasi = LinkedList()    # linked list: daftar donasi

# donasi awal: [nama, jumlah, sisa_hari_kedaluwarsa]
for d in [["Minyak", 40, 30], ["Beras", 100, 5], ["Mie", 60, 90], ["Telur", 30, 3]]:
    daftar_donasi.tambah_depan(d)

def baca_angka(pesan):
    """Minta bilangan bulat > 0 sampai valid."""
    while True:
        try:
            nilai = int(input(pesan))
            if nilai > 0:
                return nilai
            print("  Angka harus lebih dari 0!")
        except ValueError:
            print("  Input harus berupa bilangan bulat!")


def tampil_daftar(judul, daftar):
    print("\n--- " + judul + " ---")
    for i in range(len(daftar)):
        print(str(i + 1) + ". " + daftar[i])


def tampil_tree(node, level=0):
    """Menampilkan tree secara rekursif."""
    for nama in node:
        print("   " * level + "- " + nama)
        tampil_tree(node[nama], level + 1)


# ---------- FITUR MENU ----------
def tambah_donasi():
    if riwayat.top == riwayat.maks:
        print("Riwayat donasi penuh, tidak bisa menambah donasi.")
        return
    tampil_daftar("TAMBAH DONASI - Daftar Barang", barang)
    nama = input("Nama barang: ").strip().title()
    posisi, langkah = binary_search(barang, nama, 0, len(barang) - 1)
    if posisi == -1:
        print("Barang '" + nama + "' tidak dikenali.")
        return
    jumlah = baca_angka("Jumlah (unit): ")
    hari = baca_angka("Sisa hari kedaluwarsa: ")
    tampil_daftar("Pilih gudang penerima", nama_gudang)
    g = baca_angka("Nomor gudang: ")
    if g > len(nama_gudang):
        print("Gudang tidak valid, donasi dibatalkan.")
        return
    gudang.ubah_stok(g - 1, posisi, jumlah)         # array 2D
    daftar_donasi.tambah_depan([nama, jumlah, hari])  # linked list
    riwayat.push([nama, jumlah, g - 1])             # stack
    print("Donasi tercatat! Stok " + nama + " di " + nama_gudang[g - 1] + " bertambah " + str(jumlah) + ".")


def batalkan_donasi():
    data = riwayat.pop()                            # stack: ambil donasi terakhir
    if data != None:
        posisi, langkah = binary_search(barang, data[0], 0, len(barang) - 1)
        gudang.ubah_stok(data[2], posisi, -data[1])
        daftar_donasi.hapus_depan()
        print("Donasi " + data[0] + " " + str(data[1]) + " unit dibatalkan.")


def info_barang():
    tampil_daftar("INFO BARANG (Dictionary)", barang)
    nama = input("Nama barang: ").strip().title()
    if nama in katalog:
        print("Kategori: " + katalog[nama]["kategori"])
        print("Satuan  : " + katalog[nama]["satuan"])
    else:
        print("Barang '" + nama + "' tidak ada di katalog.")


def daftar_penerima():
    nama = input("Nama penerima: ").strip()
    if nama == "":
        print("Nama tidak boleh kosong!")
        return
    antrian.enqueue(nama)
    print("Penerima didaftarkan.")


def layani_penerima():
    nama = antrian.dequeue()
    if nama != None:
        print("Melayani penerima: " + nama)


# ---------- MENU UTAMA ----------
def menu():
    while True:
        print("\n" + "=" * 45)
        print("   PANGANKITA - Gudang Bantuan Sembako")
        print("=" * 45)
        print("1.  Lihat stok gudang")
        print("2.  Tambah donasi")
        print("3.  Batalkan donasi terakhir (Stack)")
        print("4.  Riwayat donasi (Stack)")
        print("5.  Daftar donasi (Linked List)")
        print("6.  Info barang (Dictionary)")
        print("7.  Kategori barang (Tree)")
        print("8.  Daftar penerima (Queue)")
        print("9.  Layani penerima (Queue)")
        print("10. Lihat antrian penerima (Queue)")
        print("11. Rekap total stok (Rekursi)")
        print("12. Keluar")
        pilih = baca_angka("Pilih menu: ")

        if pilih == 1:
            gudang.lihat_stok()
        elif pilih == 2:
            tambah_donasi()
        elif pilih == 3:
            batalkan_donasi()
        elif pilih == 4:
            print("\n--- RIWAYAT DONASI ---")
            riwayat.display()
        elif pilih == 5:
            print("\n--- DAFTAR DONASI ---")
            daftar_donasi.tampil()
        elif pilih == 6:
            info_barang()
        elif pilih == 7:
            print("\n--- KATEGORI BARANG ---")
            tampil_tree(tree)
        elif pilih == 8:
            daftar_penerima()
        elif pilih == 9:
            layani_penerima()
        elif pilih == 10:
            print("\n--- ANTRIAN PENERIMA ---")
            antrian.display()
        elif pilih == 11:
            gudang.rekap_stok()
        elif pilih == 12:
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


if __name__ == "__main__":
    menu()
