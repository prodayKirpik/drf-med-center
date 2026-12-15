from rest_framework import status, request
from rest_framework.decorators import action
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.tokens import AccessToken

from .serializers import RegisterSerializer, LoginSerializer
from .models import Log

class RegisterAPIView(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = (AllowAny,)

    # логирование действий
    def perform_create(self, serializer):
        data = serializer.save() # сохраняет только что созданные данные
        Log.objects.create(user=data, action=Log.Actions.REGISTER) # записывает их в историю

class profileAPIView(APIView):
    def get(self, request):
        return Response({
            'username': request.user.username,
            'email': request.user.email,
            'role': request.user.role,
        })
    permission_classes = (IsAuthenticated,)

class LoginAPIView(APIView): # запуск класса loginSerializer и проверка данных
    def post(self, request):
        serializer_class = LoginSerializer(data=request.data)
        serializer_class.is_valid(raise_exception=True) # если проверка не пройдена - то выдаст ошибку
        user = serializer_class.validated_data['user'] # проверка валидности данных
        token = AccessToken.for_user(user) #создание jwt token

        # логирование действий
        Log.objects.create(user=user, action=Log.Actions.LOGIN)

        return Response({'token': str(token)}, status=status.HTTP_200_OK) # возвращает клиенту token в виде текста
                                                                                # если успешно_то status 200
    permission_classes = (AllowAny,)

