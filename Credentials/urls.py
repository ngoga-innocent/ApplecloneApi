from django.urls import path
from .views import UserCredentialsView,UserCredentialsUpdateView,admin_login
from rest_framework.routers import DefaultRouter
from .views import GeneratedLinkViewSet

router = DefaultRouter()
router.register("links", GeneratedLinkViewSet, basename="links")

urlpatterns = router.urls
urlpatterns += [
    path("admin/users", UserCredentialsView.as_view()),
    path("<int:pk>/", UserCredentialsUpdateView.as_view()),
    path("admin/login/", admin_login),
]
