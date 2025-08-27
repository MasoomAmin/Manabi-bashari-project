from .models import *
from django import forms
from django.utils.translation import gettext_lazy as _


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'
        labels = {
            'first_name': _("First Name"),
            'last_name': _("Last Name"),
            "father_name": _("Father Name"),
            "grandfather_name": _("GrandFather Name"),
            "gender": _("Gender"),
            "email":_("Email"),
            "phone": _("Phone Number"),
            "birth_date": _("Birth Date"),
            "reg_date": _("Registration Date"),
        }


class BirthPlaceForm(forms.ModelForm):
    class Meta:
        model = BirthPlace
        exclude = ('employee',)
        labels = {
            'province': _("Province"),
            'district': _("District"),
            'village': _("Village"),
        }

class EmployeeNationalIDForm(forms.ModelForm):
    class Meta:
        model = EmployeeNationalID
        exclude = ('employee',)
        labels = {
            "ID_type": _("ID Type"),
            "no": _("No"),
            "volume": _("Volume"),
            "page": _("Page"),
            "issue_date": _("Issue Date"),
            "religion": _("Religion"),
            "ethnicity": _("Ethnicity"),
            "marital_status": _("Marital Status"),
            "nationality": _("Nationality"),
        }
        widgets = {
            'ID_type': forms.RadioSelect  
        }

class CurrentJobPositionForm(forms.ModelForm):
    class Meta:
        model = CurrentJobPosition
        exclude = ('employee',)
        labels = {
            "job_org": _("Job Organization"),
            "job_position": _("Job Position"),
            "bast": _("Bast"),
            "qadam": _("Qadam"),
            "assigned_date": _("Assigned Date"),
        }

class CurrentEducationRecordForm(forms.ModelForm):
    class Meta:
        model = CurrentEducationRecord
        exclude = ('employee',)
        labels = {
            "degree": _("Degree"),
            "field": _("Field"),
            "institute": _("Institute"),
            "graduation_date": _("Graduation Date"),
        }

class AddressForm(forms.ModelForm):
    class Meta:
        model = Address
        exclude = ("employee","type",)

        labels = {
            "province": _("Province"),
            "district": _("District"),
            "village": _("Village"),
            "house_no": _("House No"),
            "area": _("Area"),
            "street": _("Street")
        }

class EducationHistoryForm(forms.ModelForm):
    class Meta:
        model = EducationHistory
        exclude = ("employee",)

        labels = {
            "degree": _("Degree"),
            "field": _("Field"),
            "institution": _("Institute"),
            "graduation_year": _("Graduation Date"),
        }

class EmploymentHistoryForm(forms.ModelForm):
    class Meta:
        model = EmploymentHistory
        exclude = ("employee",)

        labels = {
            "organization": _("Organization"),
            "job_title": _("Job Title"),
            "start_date": _("Start Date"),
            "end_date": _("End Date"),
        }

class ProvinceForm(forms.ModelForm):
    class Meta:
        model = Province
        fields = '__all__'

        labels = {
            "name": _("Name"),
        }

class DegreeForm(forms.ModelForm):
    class Meta:
        model = Degree
        fields = '__all__'

        labels = {
            "name": _("Name"),
        }

class DistrictForm(forms.ModelForm):
    class Meta:
        model = District
        fields = '__all__'

        labels = {
            "name": _("Name"),
            "province": _("Province"),
        }



class EmployeeImportForm(forms.Form):
    file = forms.FileField(
        label='Select Excel file',
        help_text='File should be in .xlsx format',
        widget=forms.FileInput(attrs={'accept': '.xlsx,.xls'})
    )

class VillageForm(forms.ModelForm):
    class Meta:
        model = Village
        fields = '__all__'

        labels = {
            "name": _("Name"),
        }


class EducationStatusForm(forms.ModelForm):
    class Meta:
        model = EducationStatus
        fields = '__all__'

        labels = {
            "name": _("Name"),
        }