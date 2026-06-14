from django.contrib import admin
from .models import Course, Division
from academic.models import AcademicYear

@admin.register(AcademicYear)
class AcademicYearAdmin(admin.ModelAdmin):
    list_display = ['name', 'short_name', 'start_date', 'end_date']

class DivisionInline(admin.TabularInline):
    model = Division
    extra = 1

@admin.register(Course)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ('short_name', 'name', 'serial_order')
    inlines = [DivisionInline]

