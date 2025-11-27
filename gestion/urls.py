from django.urls import path
from . import views
from . import api_views


urlpatterns = [
    # Routes pour les catégories
    path('cartegories/', views.liste_cartegories, name='liste_cartegories'),
    path('cartegories/ajouter/', views.ajouter_cartegorie, name='ajouter_cartegorie'),
    path('cartegories/modifier/<int:id>/', views.modifier_cartegorie, name='modifier_cartegorie'),
    path('cartegories/supprimer/<int:id>/', views.supprimer_cartegorie, name='supprimer_cartegorie'),

    # Routes pour les vendeurs
    path('vendeurs/', views.liste_vendeurs, name='liste_vendeurs'),
    path('vendeurs/ajouter/', views.ajouter_vendeur, name='ajouter_vendeur'),
    path('vendeurs/modifier/<int:id>/', views.modifier_vendeur, name='modifier_vendeur'),
    path('vendeurs/supprimer/<int:id>/', views.supprimer_vendeur, name='supprimer_vendeur'),

    # Routes pour les marchés
    path('marches/', views.liste_marches, name='liste_marches'),
    path('marches/ajouter/', views.ajouter_marche, name='ajouter_marche'),
    path('marches/modifier/<int:id>/', views.modifier_marche, name='modifier_marche'),
    path('marches/supprimer/<int:id>/', views.supprimer_marche, name='supprimer_marche'),

        # API REST
    path('api/cartegories/', api_views.categorie_list_create, name='api_categorie_list_create'),
    path('api/cartegories/<int:pk>/', api_views.categorie_detail, name='api_categorie_detail'),

    path('api/vendeurs/', api_views.vendeur_list_create, name='api_vendeur_list_create'),
    path('api/vendeurs/<int:pk>/', api_views.vendeur_detail, name='api_vendeur_detail'),

    path('api/marches/', api_views.marche_list_create, name='api_marche_list_create'),
    path('api/marches/<int:pk>/', api_views.marche_detail, name='api_marche_detail'),
]
