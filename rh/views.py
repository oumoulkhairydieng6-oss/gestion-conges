from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView
from django.urls import reverse_lazy
from .models import DemandeConge, FicheEmploye, Service
from .forms import DemandeCongeForm
from django.shortcuts import render


class DashboardView(LoginRequiredMixin, ListView):
    model = DemandeConge
    template_name = 'rh/dashboard.html'
    context_object_name = 'conges'
    paginate_by = 5

    def get_queryset(self):
        return DemandeConge.objects.filter(employe=self.request.user).order_by('-date_demande')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        try:
            context['fiche'] = self.request.user.fiche
        except FicheEmploye.DoesNotExist:
            context['fiche'] = None
        return context


class ListeCongesView(LoginRequiredMixin, ListView):
    model = DemandeConge
    template_name = 'rh/liste_conges.html'
    context_object_name = 'conges'
    paginate_by = 10

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='RH').exists():
            return DemandeConge.objects.all().order_by('-date_demande')
        return DemandeConge.objects.filter(employe=user).order_by('-date_demande')


class DemandeCongeView(LoginRequiredMixin, CreateView):
    model = DemandeConge
    form_class = DemandeCongeForm
    template_name = 'rh/demande_conge.html'
    success_url = reverse_lazy('rh:liste_conges')

    def form_valid(self, form):
        form.instance.employe = self.request.user
        messages.success(self.request, 'Demande envoyée avec succès !')
        return super().form_valid(form)


class EquipeView(LoginRequiredMixin, ListView):
    model = Service
    template_name = 'rh/equipe.html'
    context_object_name = 'services'


@login_required
def valider_conge(request, pk):
    conge = get_object_or_404(DemandeConge, pk=pk)
    if request.user.groups.filter(name='RH').exists():
        action = request.POST.get('action')
        if action == 'approuver':
            conge.statut = 'approuve'
            conge.valideur = request.user
            messages.success(request, 'Congé approuvé !')
        elif action == 'rejeter':
            conge.statut = 'rejete'
            conge.valideur = request.user
            messages.warning(request, 'Congé rejeté.')
        conge.save()
    return redirect('rh:liste_conges')