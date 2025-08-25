"""
URL configuration for asyncviews project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.urls import path
from .views import async_view, sync_view, contador_view, contador_stream_view

urlpatterns = [
    path('async/', async_view, name='async_view'),
    path('sync/', sync_view, name='sync_view'),
    path('contador/', contador_view, name='contador_view'),
    path('contador-stream/', contador_stream_view, name='contador_stream_view'),
]






