from django.shortcuts import redirect
from django.conf import settings
from django.urls import resolve
from django.core.exceptions import PermissionDenied
from accounts.models import UserProfile,UserSettings
from django.utils.translation import activate

EXEMPT_URLS = [
    'login',
    'admin:index',
    'admin:login',
    # 'accounts/logIn.css'
]  # Add more named views if needed

from django.utils import translation
from django.conf import settings

from django.utils.translation import activate
from django.conf import settings

class ForceDefaultLanguageMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.user.is_authenticated:
            user_settings = UserSettings.objects.get(user__username=request.user)
            activate(user_settings.language)
        # print(request.user.settings)
              
        return self.get_response(request)
class LoginRequiredMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        resolver = resolve(request.path_info)
        if not request.user.is_authenticated and resolver.view_name not in EXEMPT_URLS:
            return redirect("login")
        return self.get_response(request)


class ManagerAccessMiddleware:
    allowed_URLs = ["main-page","employees","employee-details","login","logout","settings","edit-password","add-employee","edit-item","add-item","add-address","delete-item"]

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path_info.startswith(settings.MEDIA_URL):
            return self.get_response(request)
        if request.path_info == "/settings/login":
            return self.get_response(request)
        if request.user.is_authenticated:
            profile = UserProfile.objects.get(user__username=request.user)
            if profile.role == "manager":
                resolver = resolve(request.path_info)
                if resolver.view_name not in self.allowed_URLs:
                    raise PermissionDenied
        else:
            return redirect("login")
        

        return self.get_response(request)


class ViewerAccessMiddleware:
    allowed_URLs = ["main-page","employees","employee-details","login","logout","settings","edit-password"]

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path_info.startswith(settings.MEDIA_URL):
            return self.get_response(request)
        if request.path_info == "/settings/login":
            return self.get_response(request)
        if request.user.is_authenticated:
            profile = UserProfile.objects.get(user__username=request.user)
            if profile.role == "viewer":
                resolver = resolve(request.path_info)
                if resolver.view_name not in self.allowed_URLs:
                    raise PermissionDenied
        else:
            return redirect("login")
        return self.get_response(request)
