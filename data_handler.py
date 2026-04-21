import json
import os
from typing import List, Dict
from order import OrderLaundry
from layanan import LayananLaundry, CuciKering, Gosok, PaketKilat, StatusPesanan

class DataHandler:
    def __init__(self, filename: str = "data_laundry.json"):
        self.filename = filename
    
    def muat_semua_order(self) -> List[Dict]:
        """Memuat data dan mengembalikan sebagai list dictionary (mentah)."""
        if not os.path.exists(self.filename):
            return []
        try:
            with open(self.filename, 'r') as file:
                return json.load(file)
        except (json.JSONDecodeError, FileNotFoundError):
            return []
    
    def simpan_semua_order(self, daftar_order: List[OrderLaundry]) -> None:
        """Menyimpan list objek OrderLaundry ke file."""
        try:
            with open(self.filename, 'w') as file:
                data = [order.to_dict() for order in daftar_order]
                json.dump(data, file, indent=2)
        except IOError as e:
            print(f"Error: Gagal menyimpan data. Error: {e}")

    # Factory method untuk membuat objek dari data yang sudah disimpan
    def buat_order_dari_dict(self, data: Dict) -> OrderLaundry:
        jenis = data["jenis"]
        berat = data["berat"]
        
        if jenis == "CuciKering":
            layanan = CuciKering(berat)
        elif jenis == "Gosok":
            layanan = Gosok(berat)
        elif jenis == "PaketKilat":
            layanan = PaketKilat(berat)
        else:
            raise ValueError(f"Jenis layanan tidak dikenal: {jenis}")
        
        layanan.harga = data["harga"]
        for status in StatusPesanan:
            if status.value == data["status"]:
                layanan.status = status
                break
        
        return OrderLaundry(data["id"], data["nama"], layanan)