from django.http import HttpResponse
from django.shortcuts import render
from django.core.files.storage import FileSystemStorage
import os
from django.conf import settings
from .image_process import proses_matriks_gambar

# Create your views here.
def index(request):
    #return HttpResponse("Hello World!")
    daftar_pertanyaan = {
        "Menurut anda, siapa yang layak menang?",
        "Mengapa anda berpikir demikian?",
        "Apakah ada kandidat lain yang terbaik menurut anda selain yang sudah anda pilih?",
    }
    context={
        'nama_pengguna' : 'Jackob',
        'list_pertanyaan' : daftar_pertanyaan,
    }
    return render(request, 'polls/index.html', context)

def world(request):
    return HttpResponse("I love making websites with django.")

def detail(request):
    #return HttpResponse("The details about polling is here.")
    context = {
        'pertanyaan' : "Are you for the frontend or backend?"
    }
    return render(request, 'polls/detail.html', context)

def emi(request):
    if request.method == 'POST' and request.FILES.get('gambar'):
        file_gambar = request.FILES['gambar']
        fs = FileSystemStorage()
        
        # 1. Simpan file (kamu pakai nama variabel 'filename' dengan huruf kecil semua)
        filename = fs.save(file_gambar.name, file_gambar)
        
        # 2. Ambil URL gambarnya untuk dikirim ke template nanti
        url_gambar = fs.url(filename)
        
        # 3. Ambil path absolut (Ganti 'nama_file' jadi 'filename' sesuai variabel di atas)
        path_absolut_gambar = os.path.join(settings.MEDIA_ROOT, filename)
        
        # 4. PANGGIL FUNGSI REKAYASA MATRIKS
        proses_matriks_gambar(path_absolut_gambar)
        
        # 5. Kirim url gambar ke template 'polls/emi.html' (sesuaikan dengan return default-mu)
        return render(request, 'polls/emi.html', {'url_gambar': url_gambar})
        
    return render(request, 'polls/emi.html')


def results(request):
    return HttpResponse("The result of the current poll is here.")

def datapeserta(request):
    return render(request, 'polls/datapeserta.html')

#def login(request){
#    return render(request, );
#}