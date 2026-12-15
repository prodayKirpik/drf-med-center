from django.urls import path
from .views import (DoctorsApiView,
                    DoctorCreateAPIView,
                    DoctorDeleteAPIView)

urlpatterns = [
    path('doctors', DoctorsApiView.as_view()),
    path('create/', DoctorCreateAPIView.as_view()),
    path('delete/<int:pk>/', DoctorDeleteAPIView.as_view()),
]