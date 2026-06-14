from django.db import models
from django.core.exceptions import ValidationError

class AcademicYear(models.Model):
    name = models.CharField(max_length=30, unique=True)  # e.g. "2025-26"
    short_name = models.CharField(max_length=15, unique=True)  # e.g. "25-26"
    start_date = models.DateField()
    end_date = models.DateField()

    def __str__(self):
        return self.name

class Course(models.Model):
    pk_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)
    short_name = models.CharField(max_length=20)
    serial_order = models.PositiveSmallIntegerField(unique=True)

    class Meta:
        ordering = ['serial_order']

    def __str__(self):
        return self.short_name


class Division(models.Model):
    name = models.CharField(max_length=20)  # e.g., "A", "B"
    class_ref = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='divisions')

    class Meta:
        unique_together = ('class_ref', 'name')
        ordering = ['class_ref__serial_order', 'name']

    def __str__(self):
        return self.name  # Show only "A", "B", etc.

    def save(self, *args, **kwargs):
        if not self.class_ref_id:
            raise ValidationError("Division must be linked to a class.")
        super().save(*args, **kwargs)

