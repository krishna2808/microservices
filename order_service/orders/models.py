from django.db import models

# Create your models here.


class Order(models.Model):
    user_id = models.IntegerField()
    amount = models.FloatField()
    status = models.CharField(max_length=20, default="CREATED")
