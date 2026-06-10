"""
URL configuration for eshop_detektory_kovu project.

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

from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'produkt/<int:produkt_id>/',
        views.detail_produktu,
        name='detail_produktu'
    ),

    path(
        'kategorie/',
        views.seznam_kategorii,
        name='kategorie'
    ),
]

urlpatterns = [
    path('', views.home, name='home'),
    path('produkt/<int:produkt_id>/', views.detail_produktu, name='detail_produktu'),
    path('kategorie/', views.seznam_kategorii, name='kategorie'),

    path('kosik/', views.kosik, name='kosik'),
    path('pridat/<int:produkt_id>/', views.pridat_do_kosiku, name='pridat_do_kosiku'),
    path('odebrat/<int:produkt_id>/', views.odebrat_z_kosiku, name='odebrat_z_kosiku'),
    path('objednat/', views.objednat, name='objednat'),
    path('kategorie/<int:kategorie_id>/', views.produkty_podle_kategorie, name='produkty_kategorie'),
]