from django.contrib import admin
from .models import SchoolSettings

@admin.register(SchoolSettings)
class SchoolSettingsAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        # Only allow one settings object
        return not SchoolSettings.objects.exists()