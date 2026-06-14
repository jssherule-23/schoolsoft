from django.contrib import admin
from django import forms
from .models import Employee, Designation, Department, EmployeeType, Section


class NoAutoCompleteForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'autocomplete': 'off'})

@admin.register(Designation)
class DesignationAdmin(admin.ModelAdmin):
    form = NoAutoCompleteForm
    search_fields = ['name']

@admin.register(Department)
  
class DepartmentAdmin(admin.ModelAdmin):
    form = NoAutoCompleteForm
    search_fields = ['name']

@admin.register(EmployeeType)
class EmployeeTypeAdmin(admin.ModelAdmin):
    form = NoAutoCompleteForm
    list_display = ['name']
    search_fields = ['name']

@admin.register(Section)
class SectionAdmin(admin.ModelAdmin):
    form = NoAutoCompleteForm
    list_display = ('name', 'section_order')
    list_editable = ('section_order',)
    search_fields = ('name',)

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    form = NoAutoCompleteForm

    list_display = (
        'employee_id', 'first_name', 'last_name',
        'designation', 'section', 'department', 'phone', 'active'
    )
    list_filter = ('designation', 'section', 'designation__employee_type', 'department', 'active')
    search_fields = ('employee_id', 'first_name', 'last_name', 'email', 'phone', 'aadhar_number', 'pan_card')

    fieldsets = (
        ('Basic Info', {
            'fields': ('employee_id', 'first_name', 'last_name', 'gender', 'dob', 'photo')
        }),
        ('Contact & Personal Details', {
            'fields': ('email', 'phone', 'aadhar_number', 'pan_card')
        }),
        ('Work Info', {
            'fields': ('joining_date', 'designation', 'section', 'department', 'qualification', 'experience_years')
        }),
        ('Financial Info', {
            'fields': ('salary', 'bank_account_number')
        }),
        ('Documents', {
            'fields': ('resume', 'certificates')
        }),
        ('Status', {
            'fields': ('active',)
        }),
    )

    def employee_type(self, obj):
        return obj.designation.employee_type.name
    employee_type.short_description = 'Employee Type'

    
