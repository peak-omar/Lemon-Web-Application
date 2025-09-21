"""
URL configuration for littlelemon project.

Routes incoming requests to views and APIs.
"""

from django.contrib import admin
from django.urls import path, include
from rest_framework import routers
from rest_framework.authtoken.views import obtain_auth_token
from restaurant import views
from restaurant.views import index

# DRF Router for ViewSets
router = routers.DefaultRouter()
router.register(r"tables", views.BookingViewSet)

urlpatterns = [
    # Frontend index view
    path("", index, name="home"),

    # Django Admin
    path("admin/", admin.site.urls),

    # Restaurant API
    path("api/menu/", include(("restaurant.urls", "restaurant"), namespace="menu")),
    path("api/booking/", include(router.urls)),

    # Authentication (Djoser)
    path("auth/", include("djoser.urls")),
    path("auth/", include("djoser.urls.authtoken")),

    # Token Authentication
    path("api-token-auth/", obtain_auth_token, name="api_token_auth"),

    # (Optional) DRF schema & docs for testing APIs
    path("api-auth/", include("rest_framework.urls", namespace="rest_framework")),
]
