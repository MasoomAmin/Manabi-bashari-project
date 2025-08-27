from django.urls import path

from . import views

urlpatterns = [
    path('login', views.LoginView.as_view(), name='login'),
    path('add_user/', views.addUser.as_view(), name='add-user'),
    path('logout/', views.LogoutView.as_view(), name='logout'),
    path('delete_user/<int:pk>/', views.delete_user, name='delete-user'),
    path("settings", views.Settings.as_view(), name="settings"),
    path("edit/edit-credentials/<int:id>",
         views.EditPassword.as_view(), name="edit-password"),
    path("users-list",views.UsersView.as_view(),name="users-list"),
]
