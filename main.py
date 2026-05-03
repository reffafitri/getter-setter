from sistem_kasir import Produk, Keranjang

def main():
    p1 = Produk("Kopi Kenangan", 10)
    p2 = Produk("Susu UHT", 5)
    p3 = Produk("mie ayam geprek", 2)

    p1.harga = 15000
    p2.stok = -10

    print("Harga Kopi:", p1._harga)
    print("Stok Susu:", p2._stok)
    

    print("Harga Kopi setelah update:", p1._harga)
    print("Stok Susu setelah update:", p2._stok)

    keranjang_saya = Keranjang(member=False)

    keranjang_saya.tambah_produk(p1, 2)
    keranjang_saya.tambah_produk(p2, 8)
    keranjang_saya.tambah_produk(p3, 1)

    keranjang_saya.cetak_struk()
    keranjang_saya.bayar(300000)

if __name__ == "__main__":
    main()