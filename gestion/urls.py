from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('supprimer/<int:id>/', views.supprimer_livre, name='supprimer_livre'),
    path('emprunter/<int:id>/', views.emprunter_livre, name='emprunter_livre'),
    path('rendre/<int:id>/', views.rendre_livre, name='rendre_livre'),
]