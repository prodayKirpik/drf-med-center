from _pyrepl.commands import delete

from django.urls import path

from appointments.views import AppointmentsListAPIView, AppointmentsCreateAPIView, AppointmentsDeleteAPIView, \
    AppointmentsBusyAPIView, AppointmentsMyAPIView

urlpatterns = [
    path('view_all/', AppointmentsListAPIView.as_view()),
    path('view/', AppointmentsBusyAPIView.as_view()),
    path('my/', AppointmentsMyAPIView.as_view()),
    path('create/', AppointmentsCreateAPIView.as_view()),
    path('delete/<int:pk>/', AppointmentsDeleteAPIView.as_view()),
]