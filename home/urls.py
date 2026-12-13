from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('sobre/', views.sobre, name='sobre'),
    path('contato/', views.contato, name='contato'),
    path('ajuda/', views.ajuda, name='ajuda'),

    path('dia-semana/', views.dia_semana, name='dia_semana'),
    path('dia-semana/<int:numero>/', views.dia_semana, name='dia_semana_numero'),

    path('perfil/', views.perfil, name='perfil'),
    path('perfil/<str:nome>/', views.perfil, name='perfil_nome'),

    path('item/', views.itens, name='itens'),
    path('item/<int:id>/', views.item_detalhe, name='item_detalhe'),
]