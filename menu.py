from typing import List
from order import OrderLaundry
from layanan import CuciKering, Gosok, PaketKilat
from data_handler import DataHandler

class SistemLaundry:
    def __init__(self):
        self.__daftar_order: List[OrderLaundry] = []
        self.__data_handler = DataHandler()
        self.__next_id = 1  # ID dimulai dari 1
        self.__muat_data()
    
    def __muat_data(self) -> None:
        """Memuat data dari file dan menentukan ID berikutnya."""
        data_mentah = self.__data_handler.muat_semua_order()
        if not data_mentah:
            return

        # Ubah data mentah menjadi objek
        self.__daftar_order = [self.__data_handler.buat_order_dari_dict(d) for d in data_mentah]
        
        # Cari ID terbesar untuk menentukan ID berikutnya
        if self.__daftar_order:
            id_terbesar = max(int(order.id) for order in self.__daftar_order)
            self.__next_id = id_terbesar + 1
            print(f"Berhasil memuat {len(self.__daftar_order)} pesanan.")
    
    def __simpan_data(self) -> None:
        """Menyimpan semua perubahan ke file."""
        self.__data_handler.simpan_semua_order(self.__daftar_order)
    
    def tambah_order(self, nama: str, jenis_layanan: str, berat: float) -> bool:
        # Buat ID baru dengan format 2 digit (01, 02, ...)
        id_baru = f"{self.__next_id:02d}"
        
        # Pilih jenis layanan
        layanan_map = {
            "cuci kering": CuciKering,
            "gosok": Gosok,
            "paket kilat": PaketKilat
        }
        layanan_class = layanan_map.get(jenis_layanan.lower())
        if not layanan_class:
            print("Jenis layanan tidak valid!")
            return False
        
        # Buat objek dan tambahkan ke daftar
        layanan = layanan_class(berat)
        order_baru = OrderLaundry(id_baru, nama, layanan)
        self.__daftar_order.append(order_baru)
        
        # Siapkan ID untuk pesanan selanjutnya dan simpan data
        self.__next_id += 1
        self.__simpan_data()
        
        print(f"Pesanan berhasil ditambahkan dengan ID: {order_baru.id}")
        return True
    
    def tampilkan_semua_order(self) -> None:
        if not self.__daftar_order:
            print("Belum ada pesanan.")
            return
        
        print("\n--- DAFTAR PESANAN ---")
        for order in self.__daftar_order:
            print(f"ID: {order.id} | Nama: {order.nama} | Layanan: {order.layanan.__class__.__name__} | Berat: {order.layanan.berat}kg | Harga: Rp {order.layanan.harga} | Status: {order.layanan.status.value}")
        print("-----------------------")
    
    def update_status_order(self, id_order: str) -> bool:
        """Mencari order berdasarkan ID dan mengupdate statusnya."""
        for order in self.__daftar_order:
            if order.id == id_order:
                order.update_status()
                self.__simpan_data()
                print(f"Status ID {id_order} sekarang: {order.layanan.status.value}")
                return True
        
        print(f"Pesanan dengan ID '{id_order}' tidak ditemukan.")
        return False
    
    def tampilkan_menu(self) -> None:
        """Menu utama aplikasi."""
        while True:
            print("\n===== MENU LAUNDRY =====")
            print("1. Tambah Pesanan")
            print("2. Lihat Semua Pesanan")
            print("3. Update Status")
            print("4. Keluar")
            print("==========================")
            
            pilihan = input("Pilih menu (1-4): ")
            
            if pilihan == "1":
                self.__menu_tambah_order()
            elif pilihan == "2":
                self.tampilkan_semua_order()
            elif pilihan == "3":
                self.__menu_update_status()
            elif pilihan == "4":
                print("Sampai jumpa!")
                break
            else:
                print("Pilihan tidak ada.")
    
    def __menu_tambah_order(self) -> None:
        print("\n--- TAMBAH PESANAN ---")
        nama = input("Nama Santri: ")
        
        while True:
            try:
                berat = float(input("Berat (kg): "))
                if berat > 0:
                    break
                print("Berat harus lebih dari 0!")
            except ValueError:
                print("Masukkan angka yang benar!")
        
        print("Jenis Layanan: 1. Cuci Kering, 2. Gosok, 3. Paket Kilat")
        pilihan_layanan = input("Pilih (1-3): ")
        
        layanan_map = {"1": "cuci kering", "2": "gosok", "3": "paket kilat"}
        jenis = layanan_map.get(pilihan_layanan)
        
        if jenis:
            self.tambah_order(nama, jenis, berat)
        else:
            print("Jenis layanan tidak valid.")
    
    def __menu_update_status(self) -> None:
        print("\n--- UPDATE STATUS ---")
        self.tampilkan_semua_order()
        id_order = input("Masukkan ID pesanan: ").strip()
        self.update_status_order(id_order)