from django.db import models

# Create your models here.

class Catigoty(models.Model):
    name=models.CharField(max_length=255)
    is_active=models.BooleanField(default=True)

    def __str__(self):
        return self.name



class Product(models.Model):
    catigoty=models.ForeignKey(Catigoty, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    image=models.ImageField(upload_to='products/',blank=True,null=True)
    price = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Product2(models.Model):
    catigoty=models.OneToOneField(Catigoty, on_delete=models.CASCADE)
    name = models.CharField(max_length=255)
    price = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True) 

    def __str__(self):
        return self.name   
    
class Product3(models.Model):
    catigoty=models.ManyToManyField(Catigoty)
    name = models.CharField(max_length=255)
    price = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True) 

    def __str__(self):
        return self.name     