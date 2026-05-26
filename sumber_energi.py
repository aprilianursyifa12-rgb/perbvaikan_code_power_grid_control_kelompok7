
from abc import ABC, abstractmethod

class SumberEnergi(ABC):

    def __init__(self, nama):
        self.nama = nama

    @abstractmethod
    def hitung_daya(self):
        pass

    @abstractmethod
    def hitung_emisi(self):
        pass

    @abstractmethod
    def status(self):
        pass