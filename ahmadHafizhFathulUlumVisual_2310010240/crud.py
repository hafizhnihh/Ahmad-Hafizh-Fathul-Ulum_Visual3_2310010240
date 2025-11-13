# This Python file uses the following encoding: utf-8
import mysql.connector

class crud:
    def __init__(self):
        self.koneksiDB = mysql.connector.connect(
            host='localhost',
            user='root',
            password='',
            database='db_pertanian'
        )

    def simpanDesa(self, id_desa, nama):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO desa (id_desa, nama) VALUES (%s, %s)"
        val = (id_desa, nama)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahDesa(self, id_desa, nama):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE desa SET nama=%s WHERE id_desa=%s"
        val = (nama, id_desa)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusDesa(self, id_desa):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM desa WHERE id_desa=%s", (id_desa,))
        self.koneksiDB.commit()
        kursor.close()

    def dataDesa(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM desa ORDER BY id_desa ASC")
        return kursor.fetchall()

    def simpanKecamatan(self, id_kec, nama):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO kecamatan (id_kecamatan, nama) VALUES (%s, %s)"
        val = (id_kec, nama)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahKecamatan(self, id_kec, nama):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE kecamatan SET nama=%s WHERE id_kecamatan=%s"
        val = (nama, id_kec)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusKecamatan(self, id_kec):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM kecamatan WHERE id_kecamatan=%s", (id_kec,))
        self.koneksiDB.commit()
        kursor.close()

    def dataKecamatan(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM kecamatan ORDER BY id_kecamatan ASC")
        return kursor.fetchall()

    def simpanPetani(self, id_petani, nik, nama, telpon, lahan):
        kursor = self.koneksiDB.cursor()
        sql = "INSERT INTO petani (id_petani, nik, nama, telpon, jumlah_lahan) VALUES (%s, %s, %s, %s, %s)"
        val = (id_petani, nik, nama, telpon, lahan)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahPetani(self, id_petani, nik, nama, telpon, lahan):
        kursor = self.koneksiDB.cursor()
        sql = "UPDATE petani SET nik=%s, nama=%s, telpon=%s, jumlah_lahan=%s WHERE id_petani=%s"
        val = (nik, nama, telpon, lahan, id_petani)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusPetani(self, id_petani):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM petani WHERE id_petani=%s", (id_petani,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPetani(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM petani ORDER BY id_petani ASC")
        return kursor.fetchall()

    def simpanPenebusan(self, id_tebus, id_desa, id_kec, id_petani, nama, upk, urea):
        kursor = self.koneksiDB.cursor()
        sql = """INSERT INTO penebusan (id_penebusan, id_desa, id_kecamatan, id_petani, nama, upk, urea)
                 VALUES (%s, %s, %s, %s, %s, %s, %s)"""
        val = (id_tebus, id_desa, id_kec, id_petani, nama, upk, urea)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def ubahPenebusan(self, id_tebus, id_desa, id_kec, id_petani, nama, upk, urea):
        kursor = self.koneksiDB.cursor()
        sql = """UPDATE penebusan SET id_desa=%s, id_kecamatan=%s, id_petani=%s, nama=%s, upk=%s, urea=%s
                 WHERE id_penebusan=%s"""
        val = (id_desa, id_kec, id_petani, nama, upk, urea, id_tebus)
        kursor.execute(sql, val)
        self.koneksiDB.commit()
        kursor.close()

    def hapusPenebusan(self, id_tebus):
        kursor = self.koneksiDB.cursor()
        kursor.execute("DELETE FROM penebusan WHERE id_penebusan=%s", (id_tebus,))
        self.koneksiDB.commit()
        kursor.close()

    def dataPenebusan(self):
        kursor = self.koneksiDB.cursor(dictionary=True)
        kursor.execute("SELECT * FROM penebusan ORDER BY id_penebusan ASC")
        return kursor.fetchall()
