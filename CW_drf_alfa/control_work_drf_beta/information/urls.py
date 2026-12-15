from django.urls import path
from .views import (InformationListApiView,
                    InformationCreateApiView,
                    InformationDeleteApiView,
                    InformationDetailApiView, InformationUpdateApiView)

urlpatterns = [
    path('view/', InformationListApiView.as_view()),
    path('create/', InformationCreateApiView.as_view()),
    path('detail/<int:pk>/', InformationDetailApiView.as_view()),
    path('update/<int:pk>/', InformationUpdateApiView.as_view()),
    path('delete/<int:pk>/', InformationDeleteApiView.as_view()),
]