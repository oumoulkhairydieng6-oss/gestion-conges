from django.contrib import admin
from .models import Service, FicheEmploye, DemandeConge


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ['nom']


@admin.register(FicheEmploye)
class FicheEmployeAdmin(admin.ModelAdmin):
    list_display = ['user', 'poste', 'service', 'date_embauche', 'solde_conges']
    list_filter = ['service']
    search_fields = ['user__nom', 'user__prenom', 'poste']


@admin.register(DemandeConge)
class DemandeCongeAdmin(admin.ModelAdmin):
    list_display = ['employe', 'date_debut', 'date_fin', 'statut', 'valideur']
    list_filter = ['statut', 'employe__fiche__service']
    search_fields = ['employe__nom', 'employe__prenom']