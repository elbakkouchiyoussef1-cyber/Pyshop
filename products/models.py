from django.db import models


class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()
    stock = models.IntegerField()
    image_url = models.URLField(max_length=2083)


class Offer(models.Model):
    code = models.CharField(max_length=20, default='VCA2142')
    description = models.TextField(default='20% off all products')
    discount = models.FloatField(default=0.2)