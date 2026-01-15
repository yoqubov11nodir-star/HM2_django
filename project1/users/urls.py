from django.urls import path
from .views import get_name, phone_number

urlpatterns = [
    path('get-name/', get_name),
    path('phone-number/', phone_number)
]
