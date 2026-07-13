from django.urls import path
from django.conf import settings
from django.conf.urls.static import static
from . import views

urlpatterns = [
    path("", views.index, name='index'),
    path("world/", views.world, name='world'),
    path('detail/', views.detail, name='detail'),
    path('results/', views.results, name="results"),
    path('emi/', views.emi, name="emi"),
    #path('datapeserta/', views.datapeserta, name="datapeserta")
    #path('login/', views.login, name="login")  
]

if(settings.DEBUG):
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)