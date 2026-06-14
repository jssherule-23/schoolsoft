from django.db import models

class Address(models.Model):
    house_name = models.CharField(max_length=30, blank=True)
    road_name = models.CharField(max_length=30, blank=True)
    locality = models.CharField(max_length=30, blank=True)
    landmark = models.CharField(max_length=50, blank=True)
    city = models.CharField(max_length=30 , default='Kasaragod')
    post = models.CharField(max_length=30)
    district = models.CharField(max_length=30, default='Kasaragod')
    state = models.CharField(max_length=30, default='Kerala')
    country = models.CharField(max_length=30, default='India')
    pin_code = models.CharField(max_length=10)

    def __str__(self):
        return f"{self.house_name or ''}, {self.city}"

