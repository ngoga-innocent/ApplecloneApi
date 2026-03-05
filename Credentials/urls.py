from django.urls import path
from .views import UserCredentialsView,UserCredentialsUpdateView,admin_login

urlpatterns = [
    path("", UserCredentialsView.as_view()),
    path("<int:pk>/", UserCredentialsUpdateView.as_view()),
    path("admin/login/", admin_login),
]
