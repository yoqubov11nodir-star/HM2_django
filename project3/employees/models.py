from django.db import models

# Create your models here.

class Information(models.Model):
    name = models.CharField(max_length=20)
    age = models.IntegerField()
    year = models.IntegerField()
    job = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    
class Orders(models.Model):
    order_date = models.IntegerField()
    orders_count = models.IntegerField()

    def __str__(self):
        return self.order_date