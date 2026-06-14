from django.contrib import admin
from .models import(
    Student, AdmissionInfo, BasicInfo, CourseDetails,
    BirthDetails, ReligionInfo, StudentRepository,
    ParentInfo, LocalGuardianInfo 
    #StudentHistory
    )
from schoolsoft.utils import get_school_labels
#from common.models import Address


# ========== INLINE DEFINITIONS ==========

class AdmissionInfoInline(admin.StackedInline):
    model = AdmissionInfo
    extra = 1
    max_num = 1
    can_delete = False

class BasicInfoInline(admin.StackedInline):
    model = BasicInfo
    extra = 1
    max_num = 1
    can_delete = False

class CourseDetailsInline(admin.StackedInline):
    model = CourseDetails
    extra = 1
    max_num = 1
    can_delete = False

class BirthDetailsInline(admin.StackedInline):
    model = BirthDetails
    extra = 1
    max_num = 1
    can_delete = False

class ReligionInfoInline(admin.StackedInline):
    model = ReligionInfo
    extra = 1
    max_num = 1
    can_delete = False

class StudentRepositoryInline(admin.StackedInline):
    model = StudentRepository
    extra = 1
    max_num = 1
    can_delete = False

class ParentInfoInline(admin.StackedInline):
    model = ParentInfo
    extra = 1
    max_num = 1
    can_delete = False

class LocalGuardianInfoInline(admin.StackedInline):
    model = LocalGuardianInfo
    extra = 1
    max_num = 1
    can_delete = False
'''
class ParentAddressInline(admin.StackedInline):
    model = Address
    fk_name = 'parent_address'
    extra = 0
    max_num = 1
    can_delete = False

class GuardianAddressInline(admin.StackedInline):
    model = Address
    fk_name = 'guardian_address'
    extra = 0
    max_num = 1
    can_delete = False

class StudentHistoryInline(admin.StackedInline):
    model = StudentHistory
    extra = 0
    max_num = 1
    can_delete = False

class StudentStatusInline(admin.StackedInline):
    model = StudentStatus
    extra = 0
    max_num = 1
    can_delete = False
'''

# ========== MAIN STUDENT ADMIN ==========

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    inlines = [
        AdmissionInfoInline,
        BasicInfoInline,
        CourseDetailsInline,
        BirthDetailsInline,
        ReligionInfoInline,
        StudentRepositoryInline,
        ParentInfoInline,
        LocalGuardianInfoInline,
     #   ParentAddressInline,
      #  GuardianAddressInline,
      #  StudentHistoryInline,
      #  StudentStatusInline,
    ]

    list_display = ['__str__']

    def get_form(self, request, obj=None, **kwargs):
        form = super().get_form(request, obj, **kwargs)
        labels = get_school_labels()
        if labels:
            try:
                form.base_fields['course_details'].label = labels.label_course
            except KeyError:
                pass
        return form
