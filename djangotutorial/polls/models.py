from django.db import models

# Create your models here.
class Penduduk(models.Model):
    nik = models.CharField(max_length=16, unique = True, verbose_name="NIK")
    nama_lengkap = models.CharField(max_length = 150)
    JENIS_KELAMIN_CHOICE = [('L', 'Laki-laki'),
                            ('P', 'Perempuan'),
                            ]
    jenis_kelamin = models.CharField(max_length=1, choices=JENIS_KELAMIN_CHOICE)
    alamat= models.TextField(blank=True, null=True)
    tanggal_lahir = models.DateField()

    rt = models.IntegerField(verbose_name="RT")
    rw = models.IntegerField(verbose_name="RW")

    def __str__(self):
        return f"{self.nama_lengkap} ({self.nik})"