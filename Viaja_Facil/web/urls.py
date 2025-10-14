"""
URL configuration for Viaja_Facil project.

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
from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    ## Pagina principal ##
    path('', views.vuelos, name='vuelos'),
    path('hoteles/', views.hoteles, name='hoteles'),
    path('Apaquetes/', views.Apaquetes, name='Apaquetes'),

    ## Panel de administración ##
    path('panel/', views.panel, name='panel'),
    path('actividades/', views.actividades, name='actividades'),
    path('alojamientos/', views.alojamientos, name='alojamientos'),
    path('paquetes/', views.paquetes, name='paquetes'),
    path('admVuelos/', views.admVuelos, name='admVuelos'),
]