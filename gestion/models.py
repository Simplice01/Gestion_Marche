from django.db import models

# Create your models here.
class Cartegorie(models.Model):
  nom=models.CharField(max_length=100)
  description=models.TextField(blank=True)
  class Meta:
    ordering=['nom']
  def __str__(self):
    return self.nom
  
class Marche(models.Model):
  nom=models.CharField(max_length=100)
  localisation=models.TextField(blank=True)
  nombreplace=models.IntegerField()
  class Meta:
    ordering=['nom']
  def __str__(self):
    return self.nom

class Vendeur(models.Model):
  nom=models.CharField(max_length=100)
  prenom=models.CharField(max_length=100)
  age=models.IntegerField()

  cartegorie=models.ForeignKey(Cartegorie,on_delete=models.CASCADE,related_name='vendeur')
  marche=models.ManyToManyField(Marche,related_name='vendeur')
  class Meta:
    ordering=['nom']
  def __str__(self):
    return self.nom   