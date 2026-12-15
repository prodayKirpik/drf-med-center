"""
URL configuration for control_work_drf_alfa project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
import os

urlpatterns = [
    path(f'{os.getenv('SECRET_ADMIN_URL')}/', admin.site.urls),
    path('api/user/', include('users.urls')),
                                    # register
                                    # profile
                                    # login
                                    # token
                                    # refresh token
    path('api/doctors/', include('doctors.urls')),
                                    # doctors
                                    # create
                                    # delete
    path('api/information/', include('information.urls')),
                                    # view
                                    # create
                                    # detail
                                    # delete
    path('api/appointments/', include('appointments.urls')),
                                    # view_all - for admin
                                    # view by search=.... - for users
                                    # create
                                    # delete
]
