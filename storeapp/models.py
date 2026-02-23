from django.db import models

# Create your models here.
class Product(models.Model):
    Productname = models.CharField(max_length=50)
    Quantity = models.IntegerField()
    Price = models.IntegerField()
    Description = models.TextField()

    def __str__(self):
        return self.Productname