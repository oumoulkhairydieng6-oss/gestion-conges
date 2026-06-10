from django.db import models
from accounts.models import User


class Service(models.Model):
    nom = models.CharField(max_length=100)

    def __str__(self):
        return self.nom


class FicheEmploye(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='fiche')
    poste = models.CharField(max_length=100)
    service = models.ForeignKey(Service, on_delete=models.SET_NULL, null=True)
    date_embauche = models.DateField()
    solde_conges = models.IntegerField(default=30)

    def __str__(self):
        return f"{self.user} - {self.poste}"


class DemandeConge(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('approuve', 'Approuvé'),
        ('rejete', 'Rejeté'),
    ]

    employe = models.ForeignKey(User, on_delete=models.CASCADE, related_name='conges')
    date_debut = models.DateField()
    date_fin = models.DateField()
    motif = models.TextField(blank=True)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')
    valideur = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='validations')
    date_demande = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.employe} - {self.date_debut} au {self.date_fin}"

    def nb_jours(self):
        return (self.date_fin - self.date_debut).days + 1