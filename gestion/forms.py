from django import forms
from .models import Cartegorie,Vendeur,Marche

class CartegorieForm(forms.ModelForm):
  class Meta:
    model=Cartegorie
    fields=['nom','description']

class VendeurForm(forms.ModelForm):
   class Meta:
    model=Vendeur
    fields=['nom','prenom','age','cartegorie','marche']

class MarcheForm(forms.ModelForm):
   class Meta:
    model=Marche
    fields=['nom','localisation','nombreplace']

