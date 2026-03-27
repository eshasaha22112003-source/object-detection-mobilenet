from django.db import models
from django.db import models

class TrackingData(models.Model):
    image = models.ImageField(upload_to='images/')
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.timestamp)

# Create your models here.
