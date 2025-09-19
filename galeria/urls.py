# galeria/urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('sobre_nos/', views.sobre_nos, name='sobre_nos'),
    path('contato/', views.contato, name='contato'),
    path('sucesso/', views.sucesso, name='sucesso'),
    path('<int:pk>/', views.photo_detail, name='photo_detail'),
    path('pesquisar/', views.photo_search, name='photo_search'),
]