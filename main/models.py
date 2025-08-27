from django.db import models
from django.contrib.auth.models import User


from django.utils.translation import gettext_lazy as _

GENDER_CHOICES = [
    ('male', _('Male')),
    ('female', _('Female')),
]

MARITAL_STATUS_CHOICES = [
    ('single', _('Single')),
    ('married', _('Married')),
    ('divorced', _('Divorced')),
    ('widowed', _('Widowed')),
]

TAZKIRA_TYPE_CHOICES = [
    ('paper', _('Paper')),
    ('electronic', _('Electronic')),
]

ADDRESS_TYPE_CHOICES = [
    ('permanent', _('Permanent')),
    ('current', _('Current')),
]

EDUCATION_TYPE_CHOICES = [
    ('current', _('Current')),
    ('history', _('History')),
]

LOG_CHOICES = [
    ('update', _('Update')),
    ('delete', _('Delete')),
    ('add', _('Add')),
]



from django.utils.translation import gettext_lazy as _


class Province(models.Model):
    name = models.CharField(max_length=32)
    def __str__(self):
        return self.name




class District(models.Model):
    province = models.ForeignKey(Province, on_delete=models.CASCADE,related_name="district")
    name = models.CharField(max_length=32)

    def __str__(self):
        return self.name
    
class Village(models.Model):
    district = models.ForeignKey(District, on_delete=models.CASCADE)
    name = models.CharField(max_length=32)

    def __str__(self):
        return self.name


class Employee(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    father_name = models.CharField(max_length=100)
    grandfather_name = models.CharField(max_length=100)
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, null=True)
    whatsapp_number = models.CharField(max_length=20,null=True)
    descritpion = models.TextField(null=True)
    birth_date = models.DateField(null=True)
    reg_date = models.DateField(auto_now_add=True, editable=False,null=True)
    photo = models.ImageField(
        upload_to='profile_photos/', blank=True, null=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class BirthPlace(models.Model):
    employee = models.OneToOneField(Employee, on_delete=models.CASCADE, related_name='birth_place',editable=False)
    province = models.ForeignKey(
        Province, on_delete=models.SET_NULL, null=True)
    district = models.ForeignKey(
        District, on_delete=models.SET_NULL, null=True)
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.province.name} {self.district.name} {self.village}"





class EmployeeNationalID(models.Model):
    employee = models.OneToOneField(
        Employee, on_delete=models.CASCADE, related_name='national_id',editable=False
    )
    ID_type = models.CharField(
        max_length=20, choices=TAZKIRA_TYPE_CHOICES,default="")
    no = models.CharField(max_length=50, null=True)
    volume = models.CharField(max_length=100, null=True, blank=True)
    page = models.CharField(max_length=100, null=True, blank=True)
    issue_date = models.DateField(null=True)
    religion = models.CharField(max_length=50, null=True)
    ethnicity = models.CharField(max_length=50, null=True)
    marital_status = models.CharField(
        max_length=50, choices=MARITAL_STATUS_CHOICES, null=True)
    nationality = models.CharField(max_length=50)
    

class CurrentJobPosition(models.Model):
    employee = models.OneToOneField(
        Employee, on_delete=models.CASCADE, related_name='current_job_position',editable=False)
    job_org = models.CharField(max_length=100, null=True, default="")
    job_position = models.CharField(max_length=32, null=True, default="")
    bast = models.CharField(max_length=10, null=True, default="")
    qadam = models.CharField(max_length=10, null=True, default="")

    assigned_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.job_position} at {self.job_org}"




# UPDATES: NOTE: This is a new model for degrees and should be used as a foreign key for the EducationRecord Model in the education degree field
class Degree(models.Model):
    name = models.CharField(max_length=100)
    show = models.BooleanField(default=True)

    def __str__(self):
        return self.name
    
class EducationStatus(models.Model):
    name = models.CharField(max_length=255)


    def __str__(self):
        return self.name
class CurrentEducationRecord(models.Model):
    employee = models.OneToOneField(
        Employee, on_delete=models.CASCADE, related_name='current_education',editable=False)
    degree = models.ForeignKey(Degree, on_delete=models.SET_NULL, null=True,related_name="employees")
    education_status = models.ForeignKey(EducationStatus, on_delete=models.SET_NULL, null=True,related_name="employees")
    field = models.CharField(max_length=100)
    institute = models.CharField(max_length=150)
    graduation_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.degree} - {self.institute}"


class EducationHistory(models.Model):
    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name='education_history',editable=False)
    field = models.CharField(max_length=50, null=True, )
    institution = models.CharField(max_length=150, null=True)
    graduation_year = models.CharField(max_length=32)
    degree = models.ForeignKey(Degree, on_delete=models.SET_NULL, null=True)


class EmploymentHistory(models.Model):
    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name='employment_history',editable=False)
    organization = models.CharField(max_length=150)
    job_title = models.CharField(max_length=100)
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.employee.first_name}{self.employee.last_name} - {self.organization} - {self.job_title}"



class Skill(models.Model):
    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name='skills',editable=False)
    skill = models.CharField(max_length=100)


class Address(models.Model):
    employee = models.ForeignKey(
        Employee, on_delete=models.CASCADE, related_name='addresses',editable=False)
    province = models.ForeignKey(
        Province,
        on_delete=models.SET_NULL,
        null=True,
        
    )
    district = models.ForeignKey(
        District,
        on_delete=models.SET_NULL,
        null=True,

    )
    village = models.ForeignKey(Village, on_delete=models.SET_NULL, null=True ,max_length=100)
    street = models.CharField(max_length=100,default="None")
    area = models.CharField(max_length=100)
    house_no = models.IntegerField()
    type = models.CharField(
        max_length=20, choices=ADDRESS_TYPE_CHOICES,editable=False)

    def __str__(self):
        return f"{self.type} - {self.province}"
    
    class Meta:
        unique_together = ('employee', 'type')


# UPDATES
class Log(models.Model):
    en = models.TextField(default="Hello world")
    ps = models.TextField(default="Hello world")
    fa = models.TextField(default="Hello world")
    ar = models.TextField(default="Hello world")
    log_type = models.CharField(max_length=32,choices=LOG_CHOICES,default="add")
    user = models.ForeignKey(User,on_delete=models.SET_NULL,null=True)
    date = models.DateField(auto_now_add=True)


# from django.contrib.auth.models import User
# from accounts.models import UserSettings,UserProfile

# UserSettings.objects.create(user=User.objects.get(username="dell"))
# UserProfile.objects.create(user=User.objects.get(username="dell"),role="admin")