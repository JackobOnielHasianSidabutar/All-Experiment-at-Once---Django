import numpy as np
from PIL import Image

def proses_matriks_gambar(absolute_image_path):
    """
    Fungsi untuk membuka gambar, mengubahnya menjadi matriks NumPy,
    melakukan rekayasa matriks, dan menyimpan kembali hasilnya.
    """
    # 1. Buka gambar menggunakan Pillow
    img = Image.open(absolute_image_path)
    
    # 2. Ubah gambar menjadi matriks/array NumPy
    matriks_gambar = np.array(img)
    
    # ========================================================
    # 3. TEMPAT REKAYASA MATRIKS KAMU
    # Contoh sederhana: Membalikkan baris matriks (efek vertical flip)
    matriks_terproses = matriks_gambar[::-1, :, :]
    # ========================================================
    
    # 4. Ubah kembali matriks NumPy menjadi object Gambar PIL
    img_hasil = Image.fromarray(matriks_terproses)
    
    # 5. Simpan kembali gambar hasil proses menimpa gambar asli (atau buat file baru)
    img_hasil.save(absolute_image_path)