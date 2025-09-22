from django.urls import path
from .views import sleep

urlpatterns = [
    path("", sleep),
]
