from django.db import models


class EmployeeType(models.Model):
    """Main category: Teaching, Transport, Admin, etc."""
    name = models.CharField(max_length=30, unique=True)

    def __str__(self):
        return self.name


class Designation(models.Model):
    """Job title: Driver, Principal, Van Attender, etc."""
    title = models.CharField(max_length=40)
    employee_type = models.ForeignKey(EmployeeType, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('title', 'employee_type')

    def __str__(self):
        return f"{self.title} ({self.employee_type.name})"


class Department(models.Model):
    """Optional functional group: Transport, Academic, Admin Office."""
    name = models.CharField(max_length=40, unique=True)

    def __str__(self):
        return self.name
    
class Section(models.Model):
    name = models.CharField(max_length=30, unique=True)
    section_order = models.PositiveIntegerField(default=0, help_text="Order in which the section should appear")

    class Meta:
        ordering = ['section_order', 'name']

    def __str__(self):
        return self.name

class Employee(models.Model):
    GENDER_CHOICES = (
        ('M', 'Male'),
        ('F', 'Female'),
        ('O', 'Other'),
    )

    employee_id = models.CharField(max_length=10, unique=True)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30, null=True, blank=True)
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES)
    dob = models.DateField(null=True, blank=True)
    email = models.EmailField(unique=True, null=True, blank=True)
    phone = models.CharField(max_length=15, null=True, blank=True)
    photo = models.ImageField(upload_to='employee_photos/', null=True, blank=True)

    joining_date = models.DateField( null=True, blank=True)
    designation = models.ForeignKey(Designation, on_delete=models.PROTECT)
    section = models.ForeignKey(Section, on_delete=models.SET_NULL, null=True, blank=True)
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True)
    qualification = models.CharField(max_length=100, null=True, blank=True)
    experience_years = models.PositiveIntegerField(default=0, null=True, blank=True)

    salary = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    bank_account_number = models.CharField(max_length=20, null=True, blank=True)
    pan_card = models.CharField(max_length=15, null=True, blank=True)
    aadhar_number = models.CharField(max_length=20, null=True, blank=True)

    resume = models.FileField(upload_to='employee_docs/', null=True, blank=True)
    certificates = models.FileField(upload_to='employee_docs/', null=True, blank=True)
    active = models.BooleanField(default=True) 
    
    created_at = models.DateTimeField(auto_now_add=True)
    

    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.designation})"
