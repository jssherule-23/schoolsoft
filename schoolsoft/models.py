from django.db import models

class SchoolSettings(models.Model):
    label_course = models.CharField(max_length=50, default='Class')
    label_division = models.CharField(max_length=50, default='Division')
    label_admission_no = models.CharField(max_length=50, default='Admission No')

    def __str__(self):
        return "School Settings"

    class Meta:
        verbose_name = "School Settings"