from stack import Stack
from antrian import Queue
from linked_list import LinkedList
from tree import Tree

# DICTIONARY 1: akun login -> role
akun = {
    "admin":   {"password": "admin123",   "role": "Admin"},
    "petugas": {"password": "petugas123", "role": "Petugas"},
}

# DICTIONARY 2: stok tiap gudang -> {nama gudang: {nama barang: jumlah}}
stok = {}

# DICTIONARY 3: katalog barang -> {nama barang: {kategori, satuan}}
katalog = {}

# STRUKTUR DATA LAIN
antrian = Queue(50)        # QUEUE       : antrian penerima sembako
riwayat_donasi = Stack(50) # STACK       : donasi yang bisa dibatalkan (terakhir di atas)
riwayat = LinkedList()     # LINKED LIST : riwayat semua kegiatan (terbaru di depan)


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


def pilih_gudang():
    """Tampilkan daftar gudang, return nama gudang yang dipilih (atau None)."""
    daftar = list(stok.keys())
    if len(daftar) == 0:
        print("Belum ada gudang. Minta admin menambahkan gudang dulu.")
        return None
    tampil_daftar("Pilih gudang", daftar)
    nomor = baca_angka("Nomor gudang: ")
    if nomor > len(daftar):
        print("Nomor gudang tidak valid.")
        return None
    return daftar[nomor - 1]


def barang_tersedia(g):
    """Daftar nama barang di gudang g yang stoknya masih ada."""
    hasil = []
    for nama in stok[g]:
        if stok[g][nama] > 0:
            hasil.append(nama)
    return hasil


# ---------- FITUR ADMIN ----------
def tambah_gudang():
    nama = input("Nama gudang baru: ").strip().title()
    if nama == "":
        print("Nama tidak boleh kosong!")
    elif nama in stok:
        print("Gudang sudah ada!")
    else:
        stok[nama] = {}
        riwayat.tambah_depan("Admin menambah gudang " + nama)
        print("Gudang " + nama + " ditambahkan.")


def tambah_penerima():
    nama = input("Nama penerima: ").strip()
    if nama == "":
        print("Nama tidak boleh kosong!")
        return
    antrian.enqueue(nama)
    riwayat.tambah_depan("Admin menambah penerima " + nama)
    print("Penerima didaftarkan.")


def lihat_stok():
    """Tampilkan stok satu gudang dalam bentuk TREE: Sembako > Kategori > Barang."""
    g = pilih_gudang()
    if g == None:
        return
    if len(stok[g]) == 0:
        print("Gudang " + g + " masih kosong.")
        return

    root = Tree("Sembako - " + g)
    for nama in stok[g]:
        kategori = katalog[nama]["kategori"]
        node_kategori = root.cari_anak(kategori)
        if node_kategori == None:                 # kategori baru -> buat cabang baru
            node_kategori = Tree(kategori)
            root.tambah_anak(node_kategori)
        node_kategori.tambah_anak(Tree(nama + " (" + katalog[nama]["satuan"] + ")", stok[g][nama]))

    print("")
    root.tampil()


# ---------- FITUR PETUGAS ----------
def tambah_donasi():
    if riwayat_donasi.top == riwayat_donasi.maks:
        print("Riwayat donasi penuh, tidak bisa menambah donasi.")
        return
    g = pilih_gudang()
    if g == None:
        return

    nama = input("Nama barang: ").strip().title()
    if nama == "":
        print("Nama barang tidak boleh kosong!")
        return

    if nama in katalog:                           # barang sudah pernah diinput
        kategori = katalog[nama]["kategori"]
        satuan = katalog[nama]["satuan"]
        print("Kategori: " + kategori)
        print("Satuan: " + satuan)
    else:                                         # barang baru -> minta kategori
        kategori = input("Kategori (contoh: Protein / Karbohidrat): ").strip().title()
        if kategori == "":
            print("Kategori tidak boleh kosong!")
            return
        satuan = input("Satuan barang (kg/liter/butir): ").strip().lower()
        if satuan not in ("kg", "liter", "butir"):
            print("Satuan harus kg, liter, atau butir.")
            return
        katalog[nama] = {"kategori": kategori, "satuan": satuan}

    jumlah = baca_angka("Jumlah: ")
    stok[g][nama] = stok[g].get(nama, 0) + jumlah
    riwayat_donasi.push([g, nama, jumlah])        # stack
    riwayat.tambah_depan("Donasi " + nama + " " + str(jumlah) + " " + satuan + " masuk ke " + g)   # linked list
    print("Donasi tercatat! Stok " + nama + " di " + g + " sekarang " + str(stok[g][nama]) + " " + satuan + ".")


def batalkan_donasi():
    data = riwayat_donasi.peek()                  # data = [gudang, barang, jumlah]
    if data == None:
        print("Belum ada donasi yang bisa dibatalkan.")
        return
    g = data[0]
    nama = data[1]
    jumlah = data[2]
    if stok[g][nama] < jumlah:
        print("Tidak bisa dibatalkan, sebagian donasi sudah disalurkan.")
        return
    riwayat_donasi.pop()
    stok[g][nama] -= jumlah
    riwayat.tambah_depan("Donasi " + nama + " " + str(jumlah) + " di " + g + " DIBATALKAN")
    print("Donasi " + nama + " " + str(jumlah) + " di " + g + " dibatalkan.")


def beri_sembako():
    """Layani penerima paling depan di antrian."""
    penerima = antrian.depan()
    if penerima == None:
        print("Tidak ada penerima dalam antrian.")
        return
    print("Penerima: " + penerima)
    g = pilih_gudang()
    if g == None:
        return

    paket = {}                                    # nama barang -> jumlah yang diberikan
    while True:
        tersedia = barang_tersedia(g)
        if len(tersedia) == 0:
            print("Tidak ada stok tersisa di " + g + ".")
            break
        label = []
        for nama in tersedia:
            label.append(nama + " (stok " + str(stok[g][nama]) + " " + katalog[nama]["satuan"] + ")")
        tampil_daftar("Barang di " + g, label)

        nomor = baca_angka("Nomor barang: ")
        if nomor > len(tersedia):
            print("Nomor barang tidak valid.")
        else:
            nama = tersedia[nomor - 1]
            jumlah = baca_angka("Jumlah diberikan: ")
            if jumlah > stok[g][nama]:
                print("Stok tidak cukup!")
            else:
                stok[g][nama] -= jumlah
                paket[nama] = paket.get(nama, 0) + jumlah

        lagi = input("Tambah barang lain? (y/n): ").strip().lower()
        if lagi != "y":
            break

    if len(paket) == 0:
        print("Tidak ada sembako diberikan, penerima tetap di antrian.")
        return
    antrian.dequeue()                             # penerima selesai dilayani
    isi = ""
    for nama in paket:
        if isi != "":
            isi += ", "
        isi += nama + " " + str(paket[nama]) + " " + katalog[nama]["satuan"]
    riwayat.tambah_depan("Beri sembako ke " + penerima + " dari " + g + ": " + isi)
    print("Sembako untuk " + penerima + " diberikan: " + isi)


# ---------- MENU ----------
def lihat_antrian():
    print("\n--- ANTRIAN PENERIMA ---")
    antrian.display()


def lihat_riwayat():
    print("\n--- RIWAYAT (terbaru di atas) ---")
    riwayat.tampil()


def menu_admin():
    while True:
        print("\n" + "=" * 45)
        print("   MENU ADMIN")
        print("=" * 45)
        print("1. Tambah gudang sembako")
        print("2. Tambah penerima sembako")
        print("3. Lihat stok gudang sembako")
        print("4. Lihat antrian penerima sembako")
        print("5. Lihat riwayat kegiatan admin dan petugas")
        print("6. Logout")
        pilih = baca_angka("Pilih menu: ")

        if pilih == 1:
            tambah_gudang()
        elif pilih == 2:
            tambah_penerima()
        elif pilih == 3:
            lihat_stok()
        elif pilih == 4:
            lihat_antrian()
        elif pilih == 5:
            lihat_riwayat()
        elif pilih == 6:
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


def menu_petugas():
    while True:
        print("\n" + "=" * 45)
        print("   MENU PETUGAS PENYALURAN SEMBAKO")
        print("=" * 45)
        print("1. Tambah donasi Sembako")
        print("2. Beri sembako ke penerima")
        print("3. Batalkan donasi Sembako terakhir")
        print("4. Lihat riwayat donasi sembako")
        print("5. Lihat antrian penerima Sembako")
        print("6. Lihat riwayat kegiatan admin dan petugas")
        print("7. Logout")
        pilih = baca_angka("Pilih menu: ")

        if pilih == 1:
            tambah_donasi()
        elif pilih == 2:
            beri_sembako()
        elif pilih == 3:
            batalkan_donasi()
        elif pilih == 4:
            print("\n--- DONASI YANG BISA DIBATALKAN ---")
            riwayat_donasi.display()
        elif pilih == 5:
            lihat_antrian()
        elif pilih == 6:
            lihat_riwayat()
        elif pilih == 7:
            break
        else:
            print("Pilihan tidak ada, coba lagi.")


def login():
    """Return role kalau berhasil, None kalau pilih keluar."""
    print("\n" + "=" * 45)
    print("   PANGANKITA - Gudang Bantuan Sembako")
    print("=" * 45)
    print("(ketik 'keluar' di username untuk menutup program)")
    while True:
        username = input("Username: ").strip()
        if username == "keluar":
            return None
        password = input("Password: ").strip()
        if username in akun and akun[username]["password"] == password:
            return akun[username]["role"]
        print("Username atau password salah!\n")


def main():
    while True:
        role = login()
        if role == None:
            print("Terima kasih!")
            break
        if role == "Admin":
            menu_admin()
        else:
            menu_petugas()


if __name__ == "__main__":
    main()
