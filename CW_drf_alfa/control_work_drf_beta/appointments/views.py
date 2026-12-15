from rest_framework import filters, generics
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView
from rest_framework.permissions import IsAuthenticated, IsAdminUser

from appointments.models import Appointments
from appointments.serializers import (AppointmentsSerializer,
                                      AppointmentsDetailSerializer)

from doctors.paginator import LargeResultsSetPagination

from users.models import Log


# ------------------------------ AppointmentsApi -------------------------------

class AppointmentsListAPIView(generics.ListAPIView): # можно просмотреть все сессии
    queryset = Appointments.objects.all()
    pagination_class = LargeResultsSetPagination
    serializer_class = AppointmentsDetailSerializer
    permission_classes = (IsAdminUser,)

class AppointmentsMyAPIView(generics.ListAPIView): # можно просмотреть одного клиента сессии
    serializer_class = AppointmentsSerializer
    permission_classes = (IsAuthenticated,)

    def get_queryset(self):
        return Appointments.objects.filter(
            user=self.request.user
        ).select_related('doctor')

class AppointmentsBusyAPIView(generics.ListAPIView): # можно посмореть когда определенный врач занят
    queryset = Appointments.objects.all()
    pagination_class = LargeResultsSetPagination
    serializer_class = AppointmentsSerializer

    filter_backends = (filters.SearchFilter,)
    search_fields = ('doctor__name',)
    permission_classes = (IsAuthenticated,)

class AppointmentsCreateAPIView(generics.CreateAPIView): # позволяет создовать сессии
    queryset = Appointments.objects.all()
    serializer_class = AppointmentsSerializer
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
    permission_classes = (IsAuthenticated,)

class AppointmentsDeleteAPIView(generics.DestroyAPIView): # удалит сессию и запишет в лог
    serializer_class = AppointmentsSerializer

    def get_queryset(self): # получаем данные опроделенного пользователя и не даем удалять записи других
        return Appointments.objects.filter(user=self.request.user)

    def perform_destroy(self, instance):
        Log.objects.create(user=instance.user, action=Log.Actions.DELETE_APPOINTMENT)
        instance.delete() # instance хранит инфу про удаленный объект

    permission_classes = (IsAuthenticated,)
