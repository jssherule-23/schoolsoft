from django.db import models
#from common.models import Address


class Student(models.Model):
    admission_number = models.CharField(max_length=15, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)

    def __str__(self):
        return f"{self.admission_number} - {self.first_name} {self.last_name}"


# --- Additional Details ---

class AdmissionInfo(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, 
                                   related_name='admission_info')
    admission_date = models.DateField()
    previous_school = models.CharField(max_length=100, blank=True)


class BasicInfo(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='basic_info')
    dob = models.DateField(blank=True, null=True)
    blood_group = models.CharField(max_length=5, blank=True, null=True)
    mother_tongue = models.CharField(max_length=20, blank=True, null=True)


class CourseDetails(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='course_details')
    course = models.CharField(max_length=20, blank=True, null=True)
    division = models.CharField(max_length=20, blank=True, null=True)


class BirthDetails(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='birth_details')
    place_of_birth = models.CharField(max_length=50, blank=True, null=True)


class ReligionInfo(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='religion_info')
    religion = models.CharField(max_length=20, blank=True, null=True)
    community = models.CharField(max_length=20, blank=True, null=True)
    caste = models.CharField(max_length=20, blank=True, null=True)


class StudentRepository(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='repository')
    portfolio_no = models.CharField(max_length=50, blank=True, null=True)
    uid_no = models.CharField(max_length=50, blank=True, null=True)
    cbse_reg_no = models.CharField(max_length=50, blank=True, null=True)


# --- Parent Details ---

class ParentInfo(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='parent_info')
    father_name = models.CharField(max_length=100, blank=True, null=True)
    father_mobile = models.CharField(max_length=15, blank=True, null=True)
    father_occupation = models.CharField(max_length=100, blank=True, null=True)
    mother_name = models.CharField(max_length=100, blank=True, null=True)
    mother_mobile = models.CharField(max_length=15, blank=True, null=True)
    mother_occupation = models.CharField(max_length=100, blank=True, null=True)
    annual_income = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)


# --- Local Guardian Details ---

class LocalGuardianInfo(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='guardian_info')
    name = models.CharField(max_length=100, blank=True, null=True)
    relation = models.CharField(max_length=50, blank=True, null=True)
    mobile = models.CharField(max_length=15, blank=True, null=True)

'''
class GuardianAddress(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE,
                                    related_name='guardian_address')
    house_name = models.CharField(max_length=100)
    road_name = models.CharField(max_length=100)
    panchayat = models.CharField(max_length=100)
    village = models.CharField(max_length=100)
    ward_no = models.CharField(max_length=10)
    post_office = models.CharField(max_length=100)


# --- Address ---

class StudentAddress(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, 
                                   related_name='address')
    house_name = models.CharField(max_length=100)
    road_name = models.CharField(max_length=100)
    locality = models.CharField(max_length=100)
    landmark = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    post = models.CharField(max_length=100)
    district = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    pin_code = models.CharField(max_length=10)


# --- Student History ---

class StudentHistory(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, 
                                   related_name='history')
    last_studied = models.CharField(max_length=100)
    course_studied = models.CharField(max_length=100)
    percent_mark = models.DecimalField(max_digits=5, decimal_places=2)
    tc_received_date = models.DateField(null=True, blank=True)
    student_status = models.CharField(max_length=50)
    tc_issued = models.BooleanField(default=False)
    tc_issued_date = models.DateField(null=True, blank=True)
    mark_card_issued = models.BooleanField(default=False)
    mark_card_issued_date = models.DateField(null=True, blank=True)

'''
# --- Transport Details ---

class TransportDetails(models.Model):
    student = models.OneToOneField(Student, on_delete=models.CASCADE, related_name='transport')
    route_name = models.CharField(max_length=50, blank=True, null=True)
    pickup_point = models.CharField(max_length=50, blank=True, null=True)
    drop_point = models.CharField(max_length=50, blank=True, null=True)
    van_number = models.CharField(max_length=50, blank=True, null=True)
