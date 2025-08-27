from typing import Any
from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.views import View
from django.contrib.auth import authenticate, login
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import UserForm, UserProfileForm
from .models import UserSettings
from django.urls import reverse
from django.contrib.auth import logout
from django.views.generic.edit import UpdateView
from .models import UserProfile
from django.core.exceptions import ValidationError
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.contrib.auth import update_session_auth_hash
from main.models import EducationStatus, Province,Degree,District, Village
from main.utils import user_language_pre
import socket

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except:
        return "none"


class LoginView(View):
    def get(self, request):
        if not request.user.is_authenticated:
            return render(request, "accounts/softui/logIn.html")
        return redirect(reverse("main-page"))

    def post(self, request):
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request,user)
            print(user.settings.language)
            messages.add_message(request, messages.SUCCESS,
                                 user_language_pre["success_messages"][user.settings.language]["login_success"])
            return redirect(reverse("main-page"))
        messages.add_message(
            self.request,
            messages.ERROR,
            "Login Failed !"
        )
        return render(request, "accounts/softui/logIn.html", {
        })


class addUser(View):

    def get(self, request):
        user_form = UserForm()
        profile_form = UserProfileForm()
        return render(request, f'main/softui/update.html', {
            'form': user_form,
            'profile_form': profile_form,
            "model": "user"
        })

    def post(self, request):
        user_form = UserForm(request.POST)
        profile_form = UserProfileForm(request.POST, request.FILES)

        if user_form.is_valid() and profile_form.is_valid():
            user = user_form.save(commit=False)
            user.set_password(user_form.cleaned_data['password1'])
            user.save()

            profile = profile_form.save(commit=False)
            profile.user = user
            profile.save()
            UserSettings.objects.create(user=user)
            messages.success(request, user_language_pre["success_messages"][self.request.user.settings.language]["user_creation"])
            return redirect('users-list')
        else:

            if len(user_form.cleaned_data['password1']) < 8:
                messages.error(request, "Password is too short, must be at least 8 characters{}".format(user_form.errors))
            elif user_form.cleaned_data['password1'].isdigit():
                messages.error(request, "Password cannot be entirely numeric{}".format(user_form.errors))
            else:
                messages.add_message(request,messages.ERROR, f"{user_form.error_messages}")
            return render(request, f'main/softui/update.html', {
                'form': user_form,
                'profile_form': profile_form,
                "model": "user"
            })


def delete_user(request, pk):
    try:
        user = User.objects.get(pk=pk)
        user.delete()
        messages.success(request, user_language_pre["success_messages"][request.user.settings.language]["user_deletion"])
    except User.DoesNotExist:
        messages.error(request,user_language_pre["success_messages"][request.user.settings.language]["user_not_exist"] )
    return redirect('users')


class LogoutView(View):
    def get(self, request):
        if request.user.is_authenticated:
            logout(request)
        return redirect(reverse('login'), {
            "success": "LogOut Success!"
        })


class Settings(View):

    def get(self, request):
        provinces = Province.objects.all()
        degrees = Degree.objects.all()
        districts = District.objects.all()
        villages = Village.objects.all()
        education_statuss = EducationStatus.objects.all()
        return render(request,f"accounts/softui/settings.html",{
                "provinces":provinces,
                "degrees":degrees,
                "user":request.user,   
                "ip":get_local_ip(),
                "districts":districts,
                "villages":villages,
                "education_statuss":education_statuss
                }
        )

    def post(self, request):
        user_profile = request.user.profile
        user_profile.profile_name = request.POST.get("profile_name")
        if request.POST.get("profile_image") != "":
            user_profile.photo = request.FILES.get("profile_image")
        user_profile.save()
        provinces = Province.objects.all()
        degrees = Degree.objects.all()
        user_settings = request.user.settings
        user_settings.layout = request.POST.get("layout")
        user_settings.language = request.POST.get("language")
        user_settings.organization_name = request.POST.get("org_name")
        user_settings.date_type = request.POST.get("date_type")
        user_settings.loader = request.POST.get("loader")
        user_settings.scroll_form = request.POST.get("scroll_form")
        education_statuss = EducationStatus.objects.all()

        if request.POST.get("org_logo") != "":
            user_settings.organization_logo = request.FILES.get("org_logo")
        # user_settings.loader = request.POST.get("loader")
        user_settings.save()
        districts = District.objects.all()
        
        
        messages.add_message(
            request,
            messages.SUCCESS,
            user_language_pre["success_messages"][self.request.user.settings.language]["settings"]
        )
        return render(request,f"accounts/softui/settings.html",
        {
                "provinces":provinces,
                "degrees":degrees,
                "user":request.user,        
                "ip":get_local_ip(),
                "districts":districts,
                "education_statuss":education_statuss

                        }
        )
    

    




class EditPassword(View):

    def post(self, request, id):
        current_pass = request.POST.get("current_password")
        user = User.objects.get(id=id)
        provinces = Province.objects.all()
        degrees = Degree.objects.all()
        districts = District.objects.all()
        if user.check_password(current_pass):
            new_pass = request.POST.get("new_password")
            confirm_password = request.POST.get("confirm_password")
            user_name = request.POST.get("username")
            if new_pass == confirm_password:

                user.set_password(new_pass)
                validate = UnicodeUsernameValidator()
                try:
                    validate(user_name)
                except ValidationError:
                    messages.add_message(
                        self.request, messages.ERROR, "Invalid username")
                    return render(request, "accounts/softui/settings.html", {
                        "provinces":provinces,
                        "degrees":degrees,
                        "user":request.user,        
                        "ip":get_local_ip(),
                        "districts":districts
                    })
                user.username = user_name
                user.save()

                messages.add_message(request, messages.SUCCESS,
                                     user_language_pre["success_messages"][request.user.settings.language]["pass_updated"])
                update_session_auth_hash(request, user)
            else:
                messages.add_message(
                    self.request, messages.ERROR, 
                    user_language_pre["success_messages"][request.user.settings.language]["pass_not_match"]
                    )
                return render(request, "accounts/softui/settings.html", {
                    "provinces":provinces,
                    "degrees":degrees,
                    "user":request.user,        
                    "ip":get_local_ip(),
                    "districts":districts
                })

        else:
            messages.add_message(
                self.request, messages.ERROR, 
                user_language_pre["success_messages"][request.user.settings.language]["current_pass_not_match"]
                )
            return render(request, "accounts/softui/settings.html", {
                "user": request.user,
                "provinces":provinces,
                "degrees":degrees,
                "ip":get_local_ip(),
                "districts":districts
            })

        messages.add_message(
            self.request, messages.INFO,
                user_language_pre["success_messages"][request.user.settings.language]["pass_changed"])

        return redirect("main-page")


class UsersView(View):

    def get(self,request):
        users = User.objects.all()
        return render(request,f'main/softui/users.html',{"users":users})