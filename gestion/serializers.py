from rest_framework import serializers
from .models import Cartegorie, Marche, Vendeur


# ============ Cartegorie ============
class CartegorieSerializer(serializers.ModelSerializer):
    """CRUD complet pour les catégories de marché / produit."""

    class Meta:
        model = Cartegorie
        fields = ['id', 'nom', 'description']
        read_only_fields = ['id']


# ============ Marche ============
class MarcheSerializer(serializers.ModelSerializer):
    """
    CRUD complet pour les marchés.
    - En lecture : on renvoie aussi vendeur_nom et cartegorie_nom pour le confort.
    - En écriture : on accepte vendeur (id) et cartegorie (id).
    """

    vendeur_nom = serializers.StringRelatedField(source='vendeur', read_only=True)
    cartegorie_nom = serializers.StringRelatedField(source='cartegorie', read_only=True)

    class Meta:
        model = Marche
        fields = [
            'id',
            'nom',
            'localisation',
            'nombreplace',
            'vendeur',          # <--- ID à envoyer en POST/PUT/PATCH
            'cartegorie',       # <--- ID à envoyer en POST/PUT/PATCH
            'vendeur_nom',      # lecture seulement
            'cartegorie_nom',   # lecture seulement
        ]
        read_only_fields = ['id', 'vendeur_nom', 'cartegorie_nom']


# ============ Vendeur ============
class VendeurSerializer(serializers.ModelSerializer):
    """
    CRUD complet pour les vendeurs.
    - En lecture : on renvoie cartegorie_nom + la liste des marchés du vendeur.
    - En écriture : on accepte juste la clé étrangère cartegorie (id).
    """

    cartegorie_nom = serializers.StringRelatedField(source='cartegorie', read_only=True)

    # marchés liés à ce vendeur
    marches = serializers.SerializerMethodField(read_only=True)

    def get_marches(self, obj):
        # on renvoie une mini version des marchés du vendeur
        qs = obj.marche_set.all()
        return [
            {
                'id': m.id,
                'nom': m.nom,
                'localisation': m.localisation,
                'nombreplace': m.nombreplace,
            }
            for m in qs
        ]

    class Meta:
        model = Vendeur
        fields = [
            'id',
            'nom',
            'prenom',
            'age',
            'cartegorie',      # <--- ID à envoyer
            'cartegorie_nom',  # lecture
            'marches',         # lecture
        ]
        read_only_fields = ['id', 'cartegorie_nom', 'marches']
