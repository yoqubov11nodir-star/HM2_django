from django.urls import path
from .views import get_name2, phone_number2

urlpatterns = [
    path('get-name/', get_name2),
    path('phone-number/', phone_number2)
]
