from django.shortcuts import render, redirect, get_object_or_404
from .models import Cartegorie, Vendeur, Marche
from .forms import CartegorieForm, VendeurForm, MarcheForm


def dashboard(request):
    return render(request, 'dashboard.html')

def liste_cartegories(request):
    cartegories = Cartegorie.objects.all()
    return render(request, 'gestion/liste_cartegories.html', {
        'cartegories': cartegories  # <- cohérent avec plural
    })


def ajouter_cartegorie(request):
    if request.method == 'POST':
        form = CartegorieForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_cartegories')  # <- même nom que dans urls.py
    else:
        form = CartegorieForm()

    return render(request, 'gestion/ajouter_cartegorie.html', {
        'form': form
    })


def modifier_cartegorie(request, id):
    cartegorie = get_object_or_404(Cartegorie, id=id)

    form = CartegorieForm(request.POST or None, instance=cartegorie)
    if form.is_valid():
        form.save()
        return redirect('liste_cartegories')

    return render(request, 'gestion/modifier_cartegorie.html', {
        'form': form,
        'cartegorie': cartegorie
    })



def supprimer_cartegorie(request, id):
    cartegorie = get_object_or_404(Cartegorie, id=id)

    if request.method == 'POST':
        cartegorie.delete()
        return redirect('liste_cartegories')

    return render(request, 'gestion/supprimer_cartegorie.html', {
        'cartegorie': cartegorie
    })

#--------------VENDEUR-----------------------------------------

def liste_vendeurs(request):
    vendeurs = Vendeur.objects.all()
    return render(request, 'gestion/liste_vendeurs.html', {
        'vendeurs': vendeurs  
    })

def ajouter_vendeur(request):
    if request.method == 'POST':
        form = VendeurForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_vendeurs')  
    else:
        form = VendeurForm()

    return render(request, 'gestion/ajouter_vendeur.html', {
        'form': form
    })

def modifier_vendeur(request, id):
    vendeur = get_object_or_404(Vendeur, id=id)

    form = VendeurForm(request.POST or None, instance=vendeur)
    if form.is_valid():
        form.save()
        return redirect('liste_vendeurs')

    return render(request, 'gestion/modifier_vendeur.html', {
        'form': form,
        'vendeur': vendeur
    })

def supprimer_vendeur(request, id):
    vendeur = get_object_or_404(Vendeur, id=id)

    if request.method == 'POST':
        vendeur.delete()
        return redirect('liste_vendeurs')

    return render(request, 'gestion/supprimer_vendeur.html', {
        'vendeur': vendeur
    })

#--------------Marche-----------------------------------------



def liste_marches(request):
    marches = Marche.objects.all()
    return render(request, 'gestion/liste_marches.html', {
        'marches': marches  
    })

def ajouter_marche(request):
    if request.method == 'POST':
        form = MarcheForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('liste_marches')  
    else:
        form = MarcheForm()

    return render(request, 'gestion/ajouter_marche.html', {
        'form': form
    })

def modifier_marche(request, id):
    marche = get_object_or_404(Marche, id=id)

    form = MarcheForm(request.POST or None, instance=marche)
    if form.is_valid():
        form.save()
        return redirect('liste_marches')

    return render(request, 'gestion/modifier_marche.html', {
        'form': form,
        'marche': marche
    })

def supprimer_marche(request, id):
    marche = get_object_or_404(Marche, id=id)

    if request.method == 'POST':
        marche.delete()
        return redirect('liste_marches')

    return render(request, 'gestion/supprimer_marche.html', {
        'marche': marche
    })