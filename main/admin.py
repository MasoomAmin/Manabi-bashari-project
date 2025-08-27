from django.contrib import admin

# Register your models here.
from .models import *

# admin.site.register(Employee)
admin.site.register(District)
admin.site.register(Province)
admin.site.register(EmployeeNationalID)
admin.site.register(EmploymentHistory)
admin.site.register(EducationHistory)
admin.site.register(CurrentJobPosition)
admin.site.register(Address)
admin.site.register(CurrentEducationRecord)
admin.site.register(BirthPlace)
admin.site.register(Degree)
admin.site.register(Village)
admin.site.register(Log)

from import_export.admin import ImportExportModelAdmin
from .models import Employee
from .resources import EmployeeResource

@admin.register(Employee)
class MyModelAdmin(ImportExportModelAdmin):
    resource_class = EmployeeResource