from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name='index'),
    path("world/", views.world, name='world'),
    path('detail/', views.detail, name='detail'),
    path('results/', views.results, name="results"),
    path('login/', views.login, name="login")
]