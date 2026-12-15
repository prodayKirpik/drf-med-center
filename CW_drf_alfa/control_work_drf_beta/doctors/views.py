from django.template.context_processors import request
from rest_framework import generics, viewsets, permissions
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, RetrieveAPIView
from rest_framework.permissions import IsAdminUser, IsAuthenticated, AllowAny

from users.models import Log
from .models import Doctors
from .serializers import DoctorsSerializer
from .paginator import LargeResultsSetPagination


#-------------------------------- DoctorApi --------------------------------
class DoctorsApiView(ListAPIView):
    queryset = Doctors.objects.all()
    pagination_class = LargeResultsSetPagination
    serializer_class = DoctorsSerializer
    permission_classes = (AllowAny,)

class DoctorCreateAPIView(CreateAPIView):
    queryset = Doctors.objects.all()
    serializer_class = DoctorsSerializer
    permission_classes = (IsAdminUser,) # если is_stuff = True

class DoctorDeleteAPIView(DestroyAPIView):
    queryset = Doctors.objects.all()
    serializer_class = DoctorsSerializer
    permission_classes = (IsAdminUser,)

