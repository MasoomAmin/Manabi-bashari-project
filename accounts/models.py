 # accounts/models.py

from django.contrib.auth.models import User
from django.db import models


ROLES_CHOICES = [('admin', "Admin"),
                 ('operator', "Operator"),
                 ("viewer", "Viewer"),
                 ("manager", "Manager")]

LAYOUT_CHOICES = [('rtl',"RTL"),
                  ('ltr',"LTR")]

LANGUAGES_CHOICES = [('ar',"Arabic"),
                     ('en',"English"),
                     ("ps","Pashto"),
                     ("fa","Persian")]

TEMPLATE_CHOICES = [("classic","Classic"),
                    ("talentflow","Talentflow")]

LOADER_CHOICES = [("loading","Loading"),("ball_1","Ball In Stairs"),("radiation","Radiation")]

class UserProfile(models.Model):
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="profile")
    profile_name = models.CharField(max_length=100, default="None")
    role = models.CharField(
        max_length=100, choices=ROLES_CHOICES, default="")
    photo = models.ImageField(upload_to="users", null=True, blank=True)

    def __str__(self):
        return self.user.username


class UserSettings(models.Model):
    DATE_CHOICES = [("g","Gregorian"),("s","Hijri Shamsi"),("o","Hijri Shamsi only number")]
    user = models.OneToOneField(
        User, on_delete=models.CASCADE, related_name="settings")
    
    layout = models.CharField(max_length=10,choices=LAYOUT_CHOICES,default="ltr")
    language = models.CharField(max_length=32,choices=LANGUAGES_CHOICES,default="en")
    organization_name = models.CharField(max_length=100,default="Zarkashan Private School")
    organization_logo = models.ImageField(upload_to="organizations",null=True,blank=True)
    date_type = models.CharField(max_length=30,default="gregorian",choices=DATE_CHOICES)
    loader = models.CharField(max_length=100,default="ball_1",choices=LOADER_CHOICES)
    scroll_form = models.CharField(max_length=100, default="",choices=[("scroll","Scroll"),("segmented","Segmented")])