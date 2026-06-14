from django.http import HttpResponse
from django.shortcuts import render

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

def results(request):
    return HttpResponse("The result of the current poll is here.")

def login(request){
    return render(request, );
}