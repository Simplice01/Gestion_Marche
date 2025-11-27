from django.contrib import admin
from .models import Cartegorie, Vendeur, Marche


@admin.register(Cartegorie)
class CartegorieAdmin(admin.ModelAdmin):
    """Configuration de l'affichage des catégories dans l'admin."""
    list_display = ('nom', 'description')
    search_fields = ('nom',)
    ordering = ('nom',)
    list_per_page = 20


@admin.register(Vendeur)
class VendeurAdmin(admin.ModelAdmin):
    """Configuration de l'affichage des vendeurs dans l'admin."""
    list_display = ('nom', 'prenom', 'age', 'cartegorie')
    search_fields = ('nom', 'prenom')
    list_filter = ('cartegorie',)
    ordering = ('nom',)
    list_per_page = 25


@admin.register(Marche)
class MarcheAdmin(admin.ModelAdmin):
    """Configuration de l'affichage des marchés dans l'admin."""
    list_display = ('nom', 'localisation', 'nombreplace')
    search_fields = ('nom', 'localisation')
    ordering = ('nom',)
    list_per_page = 25
