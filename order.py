from typing import Dict
from layanan import LayananLaundry

class OrderLaundry:
    def __init__(self, id_order: str, nama: str, layanan: LayananLaundry):
        self.__id = id_order
        self.__nama = nama
        self.__layanan = layanan
    
    @property
    def id(self) -> str:
        return self.__id
        
    @property
    def nama(self) -> str:
        return self.__nama
    
    @property
    def layanan(self) -> LayananLaundry:
        return self.__layanan
    
    def update_status(self) -> None:
        self.__layanan.update_status()
    
    def to_dict(self) -> Dict:
        data = self.__layanan.to_dict()
        data["id"] = self.__id
        data["nama"] = self.__nama
        return data