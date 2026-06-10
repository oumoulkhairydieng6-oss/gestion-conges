from django.urls import path
from . import views

app_name = 'rh'

urlpatterns = [
    path('', views.DashboardView.as_view(), name='dashboard'),
    path('conges/', views.ListeCongesView.as_view(), name='liste_conges'),
    path('conges/demande/', views.DemandeCongeView.as_view(), name='demande_conge'),
    path('conges/<int:pk>/valider/', views.valider_conge, name='valider_conge'),
    path('equipe/', views.EquipeView.as_view(), name='equipe'),
]