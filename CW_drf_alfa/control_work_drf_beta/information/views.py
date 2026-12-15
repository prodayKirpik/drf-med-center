from rest_framework import permissions, generics
from rest_framework.generics import ListAPIView, CreateAPIView
from rest_framework.permissions import AllowAny, IsAdminUser

from doctors.paginator import LargeResultsSetPagination
from information.models import Information
from information.serializers import InformationSerializer



class InformationListApiView(ListAPIView):
    queryset = Information.objects.all()
    pagination_class = LargeResultsSetPagination
    serializer_class = InformationSerializer
    permission_classes = (AllowAny,)

class InformationCreateApiView(generics.CreateAPIView):
    queryset = Information.objects.all()
    serializer_class = InformationSerializer

    def perform_create(self, serializer):
        serializer.save(admin=self.request.user)

    permission_classes = (IsAdminUser,)

class InformationDeleteApiView(generics.DestroyAPIView):
    queryset = Information.objects.all()
    serializer_class = InformationSerializer
    permission_classes = (IsAdminUser,)

class InformationDetailApiView(generics.RetrieveAPIView):
    queryset = Information.objects.all()
    serializer_class = InformationSerializer
    permission_classes = (AllowAny,)

class InformationUpdateApiView(generics.UpdateAPIView):
    queryset = Information.objects.all()
    serializer_class = InformationSerializer
    permission_classes = (IsAdminUser,)