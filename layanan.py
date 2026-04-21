from abc import ABC, abstractmethod
from enum import Enum
from typing import Dict

class StatusPesanan(Enum):
    DITERIMA = "Diterima"
    DICUCI = "Dicuci"
    SELESAI = "Selesai"

# Class induk untuk semua layanan
class LayananLaundry(ABC):
    def __init__(self, berat: float):
        self.__berat = berat
        self.__harga = 0.0
        self.__status = StatusPesanan.DITERIMA
    
    @property
    def berat(self) -> float:
        return self.__berat
    
    @property
    def harga(self) -> float:
        return self.__harga
    
    @harga.setter
    def harga(self, value: float):
        self.__harga = value
    
    @property
    def status(self) -> StatusPesanan:
        return self.__status
    
    @status.setter
    def status(self, value: StatusPesanan):
        self.__status = value
    
    @abstractmethod
    def hitung_harga(self) -> float:
        pass
    
    def update_status(self) -> None:
        if self.__status == StatusPesanan.DITERIMA:
            self.__status = StatusPesanan.DICUCI
        elif self.__status == StatusPesanan.DICUCI:
            self.__status = StatusPesanan.SELESAI
    
    def to_dict(self) -> Dict:
        return {
            "jenis": self.__class__.__name__,
            "berat": self.__berat,
            "harga": self.__harga,
            "status": self.__status.value
        }

# Class-class untuk jenis layanan spesifik
class CuciKering(LayananLaundry):
    TARIF_PER_KG = 5000
    def __init__(self, berat: float):
        super().__init__(berat)
        self.harga = self.hitung_harga()
    def hitung_harga(self) -> float:
        return self.berat * self.TARIF_PER_KG

class Gosok(LayananLaundry):
    TARIF_PER_KG = 3000
    def __init__(self, berat: float):
        super().__init__(berat)
        self.harga = self.hitung_harga()
    def hitung_harga(self) -> float:
        return self.berat * self.TARIF_PER_KG

class PaketKilat(LayananLaundry):
    TARIF_PER_KG = 8000
    BIAYA_TAMBAHAN = 5000
    def __init__(self, berat: float):
        super().__init__(berat)
        self.harga = self.hitung_harga()
    def hitung_harga(self) -> float:
        return (self.berat * self.TARIF_PER_KG) + self.BIAYA_TAMBAHAN