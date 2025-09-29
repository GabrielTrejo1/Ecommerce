from django.urls import path
from .views import RegisterViewAlternativa

urlpatterns = [
    path('register/', RegisterViewAlternativa.as_view(), name='register')
]