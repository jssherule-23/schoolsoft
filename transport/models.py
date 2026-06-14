from django.contrib import admin
from django import forms
from django.db import models
from django.contrib.gis.db import models as gis_models


class Bus(models.Model):
    bus_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    short_name = models.CharField(max_length=10, null=True, blank=True)
    reg_number = models.CharField(max_length=20)
    engine_number = models.CharField(max_length=20, null=True, blank=True)
    chassis_number = models.CharField(max_length=20, null=True, blank=True)
    make = models.CharField(max_length=20, null=True, blank=True)
    model_number = models.CharField(max_length=20, null=True, blank=True)
    purchase_date = models.DateField(null=True, blank=True)
    purchase_value = models.IntegerField(null=True, blank=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
         return f"{self.name} ({self.reg_number})"
    
    class Meta:
        verbose_name = "Bus"
        verbose_name_plural = "Buses"


class PickupDropArea(models.Model):
    pk_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    short_name = models.CharField(max_length=10)

    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.short_name})"


class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    route_number = models.CharField(max_length=5, unique=True, verbose_name="Route")
    short_name = models.CharField(max_length=20, verbose_name="Via Route")
    area = models.ForeignKey(
        PickupDropArea,
        to_field='pk_id',
        verbose_name="Area",
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    bus = models.ForeignKey(
        Bus,
        to_field='bus_id',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )    
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)  # hidden in admin list

    def __str__(self):
        return self.route_number
    
class RouteLocation(models.Model):
    route_loc_id = models.AutoField(primary_key=True)
    route_number = models.ForeignKey(Route, on_delete=models.CASCADE, related_name='locations')
    location = models.ForeignKey('Location', on_delete=models.PROTECT)

    class Meta:
        unique_together = ('route_number', 'location')

    def __str__(self):
        return f"{self.route_number} → {self.location.short_name}"


class Location(models.Model):
    pk_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=20)
    short_name = models.CharField(max_length=5)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.short_name})"

CATEGORY_CHOICES = [
    ('Normal','Normal'),
    ('Difficult', 'Difficult'),
    ('Very Difficult', 'Very Difficult'),
]

class PickupDropPoint(gis_models.Model):
    pk_id = gis_models.AutoField(primary_key=True)
    name = gis_models.CharField(max_length=20)
    short_name = models.CharField(max_length=10)
    category = models.CharField(max_length=20, choices= CATEGORY_CHOICES)

    location = models.ForeignKey(
        Location,
        to_field='pk_id',
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    sublocation = models.CharField(max_length=20, blank=True, null=True)
    landmark = models.CharField(max_length=20, blank=True, null=True)
    distance = models.DecimalField(max_digits=5, decimal_places=2, help_text="Distance in KM")
    farebase = models.DecimalField(max_digits=5, decimal_places=2, help_text="Distance in KM")
    narrations = models.CharField(max_length=60, blank=True, null=True)
    latitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    longitude = models.DecimalField(max_digits=9, decimal_places=6, blank=True, null=True)
    sridpoint = gis_models.PointField(geography=True, srid=4326, blank=True, null=True)
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.name} ({self.short_name})"

   


