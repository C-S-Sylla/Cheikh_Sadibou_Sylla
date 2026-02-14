from datetime import date
from django.shortcuts import render, redirect, get_object_or_404
from django.db.models import Count
from django.core.paginator import Paginator
from .models import Livre, Emprunt


def dashboard(request):
    livres_empruntes_ids = Emprunt.objects.filter(dateRetour__isnull=True).values_list('livre_id', flat=True)
    nb_dispo = Livre.objects.exclude(id__in=livres_empruntes_ids).count()

    top_auteur_data = Livre.objects.values('auteur').annotate(total=Count('auteur')).order_by('-total').first()
    top_auteur = top_auteur_data['auteur'] if top_auteur_data else "Aucun"

    livres_all = Livre.objects.all().order_by('titre')

    for livre in livres_all:
        livre.est_dispo = not Emprunt.objects.filter(livre=livre, dateRetour__isnull=True).exists()
    paginator = Paginator(livres_all, 3)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'gestion/dashboard.html', {
        'page_obj': page_obj,
        'nb_dispo': nb_dispo,
        'top_auteur': top_auteur
    })


def ajouter_livre(request):
    if request.method == "POST":
        Livre.objects.create(
            titre=request.POST.get('titre'),
            auteur=request.POST.get('auteur'),
            isbn=request.POST.get('isbn')
        )
        return redirect('dashboard')
    return render(request, 'gestion/form_livre.html')

def supprimer_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    livre.delete()
    return redirect('dashboard')


def emprunter_livre(request, id):
    livre = get_object_or_404(Livre, id=id)
    deja_pris = Emprunt.objects.filter(livre=livre, dateRetour__isnull=True).exists()
    if not deja_pris:
        Emprunt.objects.create(livre=livre)
    return redirect('dashboard')


def rendre_livre(request, id):
    emprunt = Emprunt.objects.filter(livre_id=id, dateRetour__isnull=True).first()
    if emprunt:
        emprunt.dateRetour = date.today()
        emprunt.save()
    return redirect('dashboard')