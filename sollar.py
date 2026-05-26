from sumber_energi import SumberEnergi

class sollar(SumberEnergi):
    def __init__ (self, nama, waktu_pemakaian):
        super().__init__(nama)
        self.__tingkat_bahan_bakar =  100
        self.__kapasitas_maks_baterai = 100
        self.daya = 100
        self.emisi = 150
        self.pemakaian = waktu_pemakaian
        self.baterai=100

    def hitung_daya (self):
        total_daya = self.pemakaian * self.daya
        return total_daya

    def hitung_emisi(self):
        emisi=self.pemakaian * self.emisi
        return emisi

    def bahan_bakar (self):
        return self.__tingkat_bahan_bakar

    def maks_baterai (self):
        return self.__kapasitas_maks_baterai

    
    def gunakan_baterai(self):
        self.baterai -= self.pemakaian * 10

        if self.baterai < 0:
            self.baterai = 0

    def sisa_baterai (self):
        return self.baterai

    def charge_baterai (self,baterai):
        self.baterai=self.baterai+baterai

        if self.baterai > self.__kapasitas_maks_baterai:
            print("daya charge melebihi kapasitas!")
            self.baterai=self.__kapasitas_maks_baterai

        return self.baterai
        


    def status (self):
        print (f"===SOLAR===")
        print (f"daya={self.hitung_daya()}")
        print (f"emisi={self.hitung_emisi()}")
        print (f"waktu pemakaian={self.pemakaian}  jam")
        print (f"tingkat bahan bakar={self.bahan_bakar()}")
        print (f"maksimal baterai={self.maks_baterai()}")
        print (f"sisa baterai:{self.baterai}")
        
       
class diesel(SumberEnergi):
    def __init__ (self,nama,waktu_pemakaian):
        super().__init__ (nama) 
        self.__tingkat_bahan_bakar =  150
        self.__kapasitas_maks_bahan_bakar = 150
        self.daya = 100
        self.emisi = 150
        self.pemakaian = waktu_pemakaian
        self.bahan_bakar=100

    def get_tingkat_bahan_bakar (self):
        return self.__tingkat_bahan_bakar

    def get_kapasitas_maks_bahan_bakar (self):
        return self.__kapasitas_maks_bahan_bakar

    def hitung_daya (self):
        total_daya = self.pemakaian * self.daya
        return total_daya

    def hitung_emisi(self):
        emisi=self.pemakaian * self.emisi
        return emisi

    def gunakan_bahan_bakar (self):
        self.bahan_bakar -= self.pemakaian * 15

        if self.bahan_bakar < 0:
            self.bahan_bakar = 0
    
        return self.bahan_bakar

    def sisa_bahan_bakar (self):
        return self.bahan_bakar

    def tambah_bahan_bakar (self,bahan_bakar_isi):
        self.bahan_bakar=self.bahan_bakar+bahan_bakar_isi

        if self.bahan_bakar > self.__kapasitas_maks_bahan_bakar:
            print("bahan bakar melebihi kapasitas!")
            self.bahan_bakar=self.__kapasitas_maks_bahan_bakar

        return self.bahan_bakar

    def status(self):
        print (f"===DIESEL===")
        print (f"daya={self.hitung_daya()}")
        print (f"emisi={self.hitung_emisi()}")
        print (f"waktu pemakaian={self.pemakaian} jam")
        print (f"tingkat bahan bakar={self.get_tingkat_bahan_bakar()}")
        print (f"maksimal baterai={self.get_kapasitas_maks_bahan_bakar()}")
        print (f"sisa baterai:{self.bahan_bakar}")

