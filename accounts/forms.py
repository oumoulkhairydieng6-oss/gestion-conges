from django import forms
from django.contrib.auth.forms import AuthenticationForm, PasswordChangeForm
from .models import User
from django.contrib.auth.models import Group


class InscriptionForm(forms.ModelForm):
    password1 = forms.CharField(widget=forms.PasswordInput, label='Mot de passe')
    password2 = forms.CharField(widget=forms.PasswordInput, label='Confirmer le mot de passe')

    class Meta:
        model = User
        fields = ['email', 'nom', 'prenom', 'adresse', 'date_naissance', 'photo_profil']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get('password1')
        p2 = cleaned_data.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError("Les mots de passe ne correspondent pas.")
        return cleaned_data

    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data['password1'])
        if commit:
            user.save()
            groupe = Group.objects.get(name='Employé')
            user.groups.add(groupe)
        return user


class ConnexionForm(AuthenticationForm):
    username = forms.EmailField(label='Email')


class ProfilForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['nom', 'prenom', 'adresse', 'photo_profil']