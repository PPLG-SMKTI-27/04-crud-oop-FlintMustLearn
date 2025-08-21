class bukubuku :
    def __init__(self, isbn, judul, pengarang, jumlah, terpinjam):
        self.isbn = isbn
        self.judul = judul
        self.pengarang = pengarang
        self.jumlah = jumlah
        self.terpinjam = 0

class records :
    def __init__(self, isbn, status, tanggal_pinjam, tanggal_kembali):
        self.isbn = isbn
        self.status = status
        self.tanggal_pinjam = tanggal_pinjam
        self.tanggal_kembali = tanggal_kembali
